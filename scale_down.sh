#!/bin/bash

echo "🧹 Scaling DOWN at $(date)" >> logs/scaling.log

INSTANCE=$(gcloud compute instances list \
    --format="value(name)" | grep auto-scale-instance | head -n 1)

if [ -n "$INSTANCE" ]; then
    gcloud compute instances delete $INSTANCE \
        --zone=asia-south1-a --quiet >> logs/scaling.log 2>&1
else
    echo "No instance found to delete" >> logs/scaling.log
fi