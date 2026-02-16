# 🚀 QUICK START GUIDE
## Get Your Wafer Detection System Running in 5 Minutes!

---

## ⚡ Super Fast Start

### Step 1: Backend (Terminal 1)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

✅ Backend running at: **http://localhost:8000**

### Step 2: Frontend (Terminal 2 - New Window)
```bash
cd frontend
npm install
npm run dev
```

✅ Frontend running at: **http://localhost:3000**

### Step 3: Open Browser
Go to: **http://localhost:3000**

---

## 🎯 Test the System

1. Click **"Predict"** in the navigation
2. Upload a test image from `data/sample_wafers/`
3. Click **"Analyze Defects"**
4. View your results! 🎉

---

## 📁 What You Just Built

```
✅ FastAPI Backend        → Port 8000
✅ React Frontend         → Port 3000
✅ 9 Defect Types         → Normal, Center, Edge, etc.
✅ Business Dashboard     → $8.1M savings metrics
✅ Prediction History     → Track all inspections
✅ Sample Images          → 27 test wafers generated
```

---

## 🐛 Troubleshooting

### "Python not found"
- Install Python 3.9+ from python.org
- Make sure "Add to PATH" was checked

### "Node not found"
- Install Node.js 16+ from nodejs.org
- Restart your terminal after installation

### "Port already in use"
**Backend (8000):**
```bash
# Find and kill process on port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9
```

**Frontend (3000):**
```bash
# Find and kill process on port 3000
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:3000 | xargs kill -9
```

### Backend starts but shows errors
- Make sure virtual environment is activated
- Try: `pip install -r requirements.txt --upgrade`

### Frontend shows blank page
- Check browser console (F12) for errors
- Make sure backend is running on port 8000
- Try: `npm cache clean --force && npm install`

---

## 🎓 Next Steps

### Day 1 (Today) ✅
- [x] Set up environment
- [x] Run backend and frontend
- [x] Test with sample images
- [ ] Explore the codebase
- [ ] Customize UI colors/branding

### Day 2-3 (Tomorrow)
- [ ] Add custom features
- [ ] Improve UI/UX
- [ ] Test edge cases
- [ ] Prepare for model integration

### Day 4 (Feb 19) - Integration Day
- [ ] Receive trained model from Member 1
- [ ] Receive preprocessing pipeline from Member 2
- [ ] Integrate everything
- [ ] Full end-to-end testing

### Day 5 (Feb 20)
- [ ] Bug fixes and optimization
- [ ] Performance testing
- [ ] User experience refinement

### Day 6 (Feb 21)
- [ ] Create demo video
- [ ] Prepare presentation slides
- [ ] Final testing

### Day 7 (Feb 22) - Submission Day
- [ ] Final polish
- [ ] Submit to hackathon
- [ ] Celebrate! 🎉

---

## 📖 Important Links

- **API Docs**: http://localhost:8000/docs (when backend running)
- **Frontend**: http://localhost:3000
- **Full README**: See `README.md` for detailed documentation
- **Briefing Doc**: Your complete project briefing

---

## 💡 Pro Tips

1. **Keep both terminals open** - Don't close them while developing
2. **Auto-reload enabled** - Changes to code will auto-refresh
3. **Use sample images** - Located in `data/sample_wafers/`
4. **Check API docs** - FastAPI auto-generates interactive docs
5. **Git commits** - Commit your changes regularly!

---

## 🆘 Need Help?

1. Read the error message carefully
2. Check the troubleshooting section above
3. Search the error on Google/Stack Overflow
4. Ask your teammates
5. Check the briefing document

---

## ✨ You're All Set!

Your wafer defect detection system is running! 🚀

- Test it with sample images
- Explore the code
- Customize the UI
- Prepare for model integration

**Remember**: This is Day 1 foundation. You'll integrate the real ML model on Day 4 (Feb 19).

---

**Good luck with your hackathon! You've got this! 💪**
