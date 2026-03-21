#!/bin/bash

for FILE in *.mkv; do
    echo -e "Processing video '\e[32m$FILE\e[0m'";
    ffmpeg -i "${FILE}" -c:v libx264 -preset veryslow -crf 16 -c:a aac -ab 320k -ar 48000 -y "${FILE%.mkv}.mp4";
done;
