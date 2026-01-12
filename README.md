# Compiling

```bash
pip install pyinstaller
pyinstaller --onefile main.py --name stock
cd dist
./stock add IBM			# to test the app
```

# Usage:
### Background monitoring

```bash
./stock add IBM,TSLA,RY.TO		# add stocks to have what to monitor
./stock remove TSLA			# remove unnecessary stocks
./stock &			# will launch the program in background, sending notifications for stocks that fell for more than 5%
```

### Checking stocks with graphs

```bash
./stock check IBM,TSLA # will output graphs and percentage change over the past month
```
