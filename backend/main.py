"""
SanDisk Wafer Defect Detection System - FastAPI Backend
Main application file with all API endpoints
"""

import numpy as np
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from typing import List, Dict, Any
import os
from datetime import datetime

# Import utility modules (will be created)
import sys
sys.path.insert(0, os.path.dirname(__file__))
from inference import preprocess_wafer
from app.model_inference import predict_defect, load_model
from app.metrics import calculate_business_metrics

# Initialize FastAPI app
app = FastAPI(
    title="Wafer Defect Detection API",
    description="AI-powered semiconductor wafer defect detection system for SanDisk",
    version="1.0.0"
)

# CORS configuration - allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React dev servers
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables
MODEL = None
PREDICTION_HISTORY = []

# Defect class names
DEFECT_CLASSES = [
    "Normal",
    "Center",
    "Donut",
    "Edge-Loc",
    "Edge-Ring",
    "Loc",
    "Near-full",
    "Random",
    "Scratch",
    "none"  # In case of edge cases
]


@app.on_event("startup")
async def startup_event():
    """Load ML model on startup"""
    global MODEL
    print("🚀 Starting Wafer Defect Detection API...")
    try:
        MODEL = load_model()
        print("✅ Model loaded successfully!")
    except Exception as e:
        print(f"⚠️  Model not loaded (using mock mode): {e}")
        MODEL = None


@app.get("/")
async def root():
    """Root endpoint - API health check"""
    return {
        "message": "Wafer Defect Detection API",
        "status": "running",
        "version": "1.0.0",
        "model_loaded": MODEL is not None
    }


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "model_status": "loaded" if MODEL is not None else "mock_mode",
        "total_predictions": len(PREDICTION_HISTORY)
    }


@app.post("/predict")
async def predict_wafer_defect(file: UploadFile = File(...)):
    """
    Main prediction endpoint
    
    Input: Wafer map image (PNG, JPG, JPEG)
    Output: Defect classification + confidence + Grad-CAM
    """
    
    # Validate file type
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    try:
        # Read image file
        image_bytes = await file.read()
        
        # Convert to numpy array
        from PIL import Image
        import io
        image_pil = Image.open(io.BytesIO(image_bytes))
        image_array = np.array(image_pil)

        # Preprocess using team's function (returns tensor)
        preprocessed_tensor = preprocess_wafer(image_array)

        # Convert to numpy for model_inference
        preprocessed_image = preprocessed_tensor.cpu().numpy()

        # Get prediction
        result = predict_defect(preprocessed_image, MODEL)
        
        # Add metadata
        result["filename"] = file.filename
        result["timestamp"] = datetime.now().isoformat()
        result["upload_size_kb"] = len(image_bytes) / 1024
        
        # Store in history
        PREDICTION_HISTORY.append(result)
        
        return JSONResponse(content=result)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


@app.post("/predict-batch")
async def predict_batch(files: List[UploadFile] = File(...)):
    """
    Batch prediction endpoint
    
    Input: Multiple wafer map images
    Output: List of predictions
    """
    
    if len(files) > 20:
        raise HTTPException(status_code=400, detail="Maximum 20 files allowed per batch")
    
    results = []
    
    for file in files:
        try:
            image_bytes = await file.read()

            # Convert to numpy array
            image_pil = Image.open(io.BytesIO(image_bytes))
            image_array = np.array(image_pil)

            # Preprocess using team's function
            preprocessed_tensor = preprocess_wafer(image_array)
            preprocessed_image = preprocessed_tensor.cpu().numpy()

            result = predict_defect(preprocessed_image, MODEL)
            
            result["filename"] = file.filename
            result["timestamp"] = datetime.now().isoformat()
            
            results.append(result)
            PREDICTION_HISTORY.append(result)
            
        except Exception as e:
            results.append({
                "filename": file.filename,
                "error": str(e),
                "status": "failed"
            })
    
    return JSONResponse(content={"results": results, "total": len(results)})


@app.get("/history")
async def get_prediction_history(limit: int = 50):
    """
    Get prediction history
    
    Query params:
    - limit: Number of recent predictions to return (default: 50)
    """
    
    recent_history = PREDICTION_HISTORY[-limit:] if limit > 0 else PREDICTION_HISTORY
    
    return JSONResponse(content={
        "history": recent_history,
        "total_predictions": len(PREDICTION_HISTORY),
        "returned": len(recent_history)
    })


@app.get("/metrics")
async def get_business_metrics():
    """
    Get business metrics and ROI calculations
    
    Returns:
    - Cost savings
    - Time savings
    - Defect distribution
    - System performance stats
    """
    
    metrics = calculate_business_metrics(PREDICTION_HISTORY)
    
    return JSONResponse(content=metrics)


@app.get("/stats")
async def get_statistics():
    """
    Get system statistics
    
    Returns:
    - Total predictions
    - Defect class distribution
    - Average confidence
    - Average inference time
    """
    
    if not PREDICTION_HISTORY:
        return JSONResponse(content={
            "total_predictions": 0,
            "message": "No predictions yet"
        })
    
    # Calculate statistics
    defect_counts = {}
    total_confidence = 0
    total_time = 0
    
    for pred in PREDICTION_HISTORY:
        defect_class = pred.get("predicted_class", "Unknown")
        defect_counts[defect_class] = defect_counts.get(defect_class, 0) + 1
        total_confidence += pred.get("confidence", 0)
        total_time += pred.get("inference_time_ms", 0)
    
    avg_confidence = total_confidence / len(PREDICTION_HISTORY)
    avg_time = total_time / len(PREDICTION_HISTORY)
    
    return JSONResponse(content={
        "total_predictions": len(PREDICTION_HISTORY),
        "defect_distribution": defect_counts,
        "average_confidence": round(avg_confidence, 2),
        "average_inference_time_ms": round(avg_time, 2)
    })


@app.delete("/history")
async def clear_history():
    """Clear prediction history"""
    global PREDICTION_HISTORY
    count = len(PREDICTION_HISTORY)
    PREDICTION_HISTORY = []
    
    return JSONResponse(content={
        "message": f"Cleared {count} predictions",
        "status": "success"
    })


@app.get("/classes")
async def get_defect_classes():
    """Get list of all defect classes"""
    
    return JSONResponse(content={
        "classes": DEFECT_CLASSES,
        "total": len(DEFECT_CLASSES)
    })


# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"error": "Endpoint not found", "path": str(request.url)}
    )


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)}
    )


if __name__ == "__main__":
    # Run server
    print("🔧 Starting Wafer Defect Detection API Server...")
    print("📍 API will be available at: http://localhost:8000")
    print("📖 API docs at: http://localhost:8000/docs")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # Auto-reload on code changes
    )
