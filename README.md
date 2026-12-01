# public internet sound storage discord bot
All credits to the original youtube video where i found the website https://www.youtube.com/watch?v=HiBYJ99tp1E

well, it watch the video and say no way, i try it and i like the idea so why not made a discord bot(i love building discord bots)

presenting...

![bot](assets/bot.png)

(ignore my discord server icon)

it's simple like the website

1. invite the bot
2. join to a voice channel (make sure is public)
3. type /join
4. type /play and type 1 or any number
5. enjoy

## Commands
![commands](assets/commands1.png)
![commands](assets/commands2.png)

## Responses
yes, with emojis
![messages](assets/messages.png)

also if you visit the website, upload any mp3 then check your audio number and enter it in the bot you can listen it!

https://publicinternetsoundstorage.net

## host it yourself

```
git clone https://github.com/SantiagortegaDev/public-internet-sound-storage-discord-bot.git
```

```
cd public-internet-sound-storage-discord-bot
```

```
pip install requirements.txt
```
if you didn't have ffmpeg already installed
```
apt install ffmpeg
```

remember to place your discord token in the .env like the .env.example

```
nano .env
```

```
python bot.py
```