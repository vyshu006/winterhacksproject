
import boto3

# Connect to Amazon Transcribe
transcribe = boto3.client(
    "transcribe",
    region_name="ap-south-1"
)

# Our video details
bucket_name = "andaaz-se-videos-uniqueid1"

file_name = "770a183a-8e60-4c36-8dc0-586759844130.mp4"

# S3 location of our video
media_uri = f"s3://{bucket_name}/{file_name}"

# Unique job name
job_name = "andaaz-se-first-transcription"

# Start transcription
response = transcribe.start_transcription_job(
    TranscriptionJobName=job_name,
    Media={
        "MediaFileUri": media_uri
    },
    MediaFormat="mp4",
    LanguageCode="hi-IN"
)

print("Transcription job started!")
print(response["TranscriptionJob"]["TranscriptionJobStatus"])
