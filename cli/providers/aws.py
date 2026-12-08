# mealchk-cli
# providers/aws.py
# ricky@rickyhewitt.dev

import boto3


# Provider must feature an image_to_string function
def image_to_string(img):
    print("Provider: aws (rekognition)")

    client = boto3.client("rekognition")

    with open(img, "rb") as image_file:
        content = image_file.read()

    response = client.detect_text(Image={"Bytes": content})

    text_detections = response.get("TextDetections", [])
    lines = [
        detection
        for detection in text_detections
        if detection.get("Type") == "LINE"
    ]

    if lines:
        print("Image analysis complete via AWS Rekognition: ")
        avg_confidence = sum(d.get("Confidence", 0.0) for d in lines) / len(lines)
        print("Confidence: ", round(avg_confidence, 2), "\n")
        text = "\n".join(d["DetectedText"] for d in lines)
        print(text)
    else:
        print("No text detected")
        text = ""

    return text
