# Building

```bash
pip install pyinstaller
pyinstaller --onefile main.py --name stock
cd dist
./stock add IBM			# to test the app
```

# Usage:
### Basic configuration

Copy to the dist directory and rename the file "config_template.json" to "config.json", and inside the config.json set your own API key which you can get for free from Alpha Vantage.
```bash
cp ../config_template.json ./config.json
```
If you want to receive email notifications too, then fill the values with your email and burner email to send notifications from in the same config.json.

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
