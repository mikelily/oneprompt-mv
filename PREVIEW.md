# 第一次試剪｜一張圖，四秒鐘

先在專案根目錄執行。需要 FFmpeg、libx264 和 AAC。範例用合成音測試聲軌，原曲請到 [YouTube](https://youtu.be/ht2QLVwhj78) 聽。

```sh
ffmpeg -n -i media/still.jpg -f lavfi -i "sine=frequency=440:duration=4" \
  -vf "scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,zoompan=z='1+0.0006*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=96:s=1280x720:fps=24" \
  -af "volume=0.15,afade=t=out:st=3:d=1" -c:v libx264 -pix_fmt yuv420p -c:a aac preview.mp4
ffprobe -v error -show_entries stream=codec_name,duration,nb_frames preview.mp4
```

預期為 96 幀、4 秒，畫面向中心緩推。換自己的圖時把第一個輸入換成圖片路徑，檢查裁切有沒有切到臉。這一步只測試合成環境。[煙火](DIRECTOR.md)需要配合各鏡的天空位置另做。

下一步可以跟 AI 說「用我的歌和鏡表，把每個剪點換算成累積幀號，再用相鄰幀號的差算每鏡長度。轉場重疊要補足素材。用原音檔做全長聲軌，最後才套字幕，先給我看副歌。」

## 第二次試剪｜同一張圖加局部微光

用原圖左上方天空做一次呼吸般的微光。中心是畫面寬的 22%、高的 20%，亮度在第二秒達峰值。換圖時先調位置與半徑，避開人臉和屋頂。

```sh
ffmpeg -n -v error -loop 1 -framerate 24 -i media/still.jpg -vf "scale=960:540,format=yuv444p,geq=lum='clip(lum(X,Y)+46*pow(sin(PI*T/4),2)*exp(-((X-211)^2+(Y-108)^2)/3600),0,255)':cb='cb(X,Y)':cr='cr(X,Y)',format=yuv420p" -frames:v 96 -c:v libx264 -preset veryfast glow.mp4
```
