from inference import predict_wafer
import numpy as np

# create dummy wafer (just for testing pipeline)
dummy_wafer = np.random.randint(0, 2, (52, 52))

result = predict_wafer(dummy_wafer)

print(result)