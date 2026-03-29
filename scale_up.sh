#!/bin/bash

echo "🚀 Scaling UP at $(date)" >> logs/scaling.log

gcloud compute instances create auto-scale-instance-$(date +%s) \
    --zone=asia-south1-a \
    --machine-type=e2-micro \
    --image-family=debian-11 \
    --image-project=debian-cloud >> logs/scaling.log 2>&1