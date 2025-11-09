import cv2
from PIL import Image
import numpy as np
import sys
import os

HIGH_QUALITY = {}
HIGH_QUALITY["Filename_Suffix"] = "High"
HIGH_QUALITY["JPEG_Quality"] = 100
HIGH_QUALITY["WEBP_Quality"] = 80
HIGH_QUALITY["Blur_Count"] = 0
HIGH_QUALITY["Blur_Radius"] = 3
HIGH_QUALITY["Resolution"] = (960, 540)
HIGH_QUALITY["Target_FPS"] = 15

MID_QUALITY = {}
MID_QUALITY["Filename_Suffix"] = "Mid"
MID_QUALITY["JPEG_Quality"] = 100
MID_QUALITY["WEBP_Quality"] = 75
MID_QUALITY["Blur_Count"] = 2
MID_QUALITY["Blur_Radius"] = 3
MID_QUALITY["Resolution"] = (960, 540)
MID_QUALITY["Target_FPS"] = 15

LOW_QUALITY = {}
LOW_QUALITY["Filename_Suffix"] = "Low"
LOW_QUALITY["JPEG_Quality"] = 100
LOW_QUALITY["WEBP_Quality"] = 70
LOW_QUALITY["Blur_Count"] = 5
LOW_QUALITY["Blur_Radius"] = 3
LOW_QUALITY["Resolution"] = (960, 540)
LOW_QUALITY["Target_FPS"] = 15


def get_images(video_capture, frame_group_size, options):
    still_reading, image = video_capture.read()
    frame_count = 0

    images = []

    while still_reading:
        if frame_count % frame_group_size == 0:
            small_image = cv2.resize(image, options["Resolution"])

            blurred_image = small_image
            for _ in range(options["Blur_Count"]):
                blurred_image = cv2.medianBlur(blurred_image, options["Blur_Radius"])

            quality_param = [int(cv2.IMWRITE_JPEG_QUALITY), options["JPEG_Quality"]]
            result, encimg = cv2.imencode(".jpg", blurred_image, quality_param)
            decimg = cv2.imdecode(encimg, int(cv2.IMREAD_COLOR))

            images.append(cv2.cvtColor(decimg, cv2.COLOR_BGR2RGB))
        
        # read next image
        still_reading, image = video_capture.read()
        frame_count += 1
    
    return images

def save_as_webp(clip_name, images, result_fps, frame_length, options):
    frames = [Image.fromarray(image) for image in images]

    frame_one = frames[0]
    filename = f"{clip_name}-{options['Filename_Suffix']}.webp"

    os.makedirs(clip_name, exist_ok=True)
    frame_one.save(f"{clip_name}/{filename}", format="WebP", 
                    append_images=frames[1:],
                    save_all=True, duration=frame_length, 
                    loop=0, quality=options["WEBP_Quality"])


def convert(clip_name, options):
    path = f"{clip_name}.mp4"

    video_capture = cv2.VideoCapture(path)
    input_fps = video_capture.get(cv2.CAP_PROP_FPS)

    result_fps = int(input_fps / int(input_fps / options["Target_FPS"]))
    frame_group_size = int(input_fps / options["Target_FPS"])

    images = get_images(video_capture, frame_group_size, options)

    original_frame_length = int(1000 / input_fps)
    frame_length = original_frame_length * frame_group_size

    save_as_webp(clip_name, images, result_fps, frame_length, options)


convert(sys.argv[1], HIGH_QUALITY)
convert(sys.argv[1], MID_QUALITY)
convert(sys.argv[1], LOW_QUALITY)







