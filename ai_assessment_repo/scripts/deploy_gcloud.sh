#!/usr/bin/env bash
set -e

PROJECT_ID="your-gcp-project-id"
REGION="us-central1"
SERVICE_NAME="ai-assessment-service"
IMAGE_NAME="gcr.io/${PROJECT_ID}/${SERVICE_NAME}:latest"

echo "Building Docker image..."
gcloud builds submit --tag "$IMAGE_NAME" .

echo "Deploying to Cloud Run..."
gcloud run deploy "$SERVICE_NAME"   --image "$IMAGE_NAME"   --platform managed   --region "$REGION"   --allow-unauthenticated   --port 8000   --memory 2Gi   --cpu 2   --max-instances 3   --timeout 900s   --set-env-vars="SUMMARIZER_MODEL=sshleifer/distilbart-cnn-12-6,EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2,CHROMA_DIR=/tmp/chroma_db"

echo "✅ Deployment complete!"
gcloud run services describe "$SERVICE_NAME" --region "$REGION" --format='value(status.url)'