# README #

This README would normally document whatever steps are necessary to get your application up and running.

### What is this repository for? ###

* Setting up flight tracker on an rpi zero with a e paper touch screen

### Related libraries

* waveshare e-paper - https://github.com/waveshare/e-Paper
* waveshare touch e-paper - https://github.com/ImamAzim/waveshare-touch-epaper

### How do I get set up? ###

* sudo raspi-config -> interface options, enable SPI and I2C
* setup and activate venv `python -m venv venv --system-site-packages && source venv/bin/activate`
* install pip dependencies `pip install -r requirements.txt`
* uninstall RPI.GPIO: `pip uninstall RPI.GPIO` (this is installed by waveshare as a secondary dependency but it causes issues)
* run `python Main.py`

### Contribution guidelines ###

* Writing tests
* Code review
* Other guidelines

### Who do I talk to? ###

* Repo owner or admin
* Other community or team contact