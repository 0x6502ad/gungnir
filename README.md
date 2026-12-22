```txt
 _________
< Gungnir >
 ---------
        \   ^__^
         \  (oo)\_______
            (__)\       )\/\
                ||----w |
                ||     ||
```
[![Python CI](https://github.com/0x6502ad/gungnir/actions/workflows/ci.yml/badge.svg)](https://github.com/0x6502ad/gungnir/actions/workflows/ci.yml)
[![Continuous Delivery](https://github.com/0x6502ad/gungnir/actions/workflows/cd.yml/badge.svg)](https://github.com/0x6502ad/gungnir/actions/workflows/cd.yml)

gungnir is a file sharing service. users can upload files to different groups and download any submitted files

## link to render server
https://gungnir-4cjd.onrender.com/

## features
* upload files to the server
* download files from the server
* (will be) upload files to groups and download from them

## running
install dependencies with pip

`pip install -r requirements.txt`

then run:

`python -m src.app`

## docker
just use the script:

`./build-and-run-docker.sh`

or do it manually.
### building
`docker build -t gungnir:latest .`

### running 
`docker run --rm -p 5000:5000 gungnir:latest`

## testing
run:

`pytest`
