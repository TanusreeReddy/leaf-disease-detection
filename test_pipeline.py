from pipeline.predict import predict_pipeline

result = predict_pipeline("test_images/samr.jpg", disease_model_name="resnet")

print(result)