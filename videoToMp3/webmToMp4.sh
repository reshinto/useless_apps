#!/bin/bash

for FILE in *.webm; do
    echo -e "Processing video '\e[32m$FILE\e[0m'";
    ffmpeg -i "${FILE}" -c:v libx264 -crf 23 -c:a aac -ab 192k -ar 44100 -y "${FILE%.webm}.mp4";
done;
