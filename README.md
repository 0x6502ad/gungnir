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
