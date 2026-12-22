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

by Igbal Rahimli, Ayhan Safarov and Zaur Valiyev

## link to render server
https://gungnir-4cjd.onrender.com/

## presentation
https://www.youtube.com/watch?v=Sxj-gY7aQy0

## features
* upload files to the server
* download files from the server
* upload files to groups and download from them

## running
install dependencies with pip

`pip install -r requirements.txt`

then run:

`python -m src.app`


## testing
run:

`pytest`

## docker
just use the script:

`./build-and-run-docker.sh`

or do it manually.
### building
`docker build -t gungnir:latest .`

### running 
`docker run --rm -p 5000:5000 gungnir:latest`

### testing
`docker run --rm gungnir:latest pytest`

## pipeline commit to production 
1. commit to a non-main branch
2. pull request to main
3. CI checks on this branch
4. merge to main
5. CI checks and CD docker deployment on main
6. render detects commit to main and auto-deploy

```mermaid
flowchart TD
    A["1. Commit to a non-main branch"] --> B["2. Open pull request to main"]
    B --> C["3. CI checks on the branch"]
    C --> D["4. Merge to main"]
    D --> E["5a. CI checks on main"]
    D --> F["5b. CD: build Docker image and push to GHCR"]
    D --> G["6. Render detects commit and auto-deploys"]
    G --> H(["Production"])
```


## design patterns
we used singleton design pattern for `File()` in  `src/fileObject.py` and `Cache()` in `src/cacheObject.py`. 

## contribution table
| team member   | gitHub handle | area                        | contributions                                    |
|---------------|---------------|-----------------------------|--------------------------------------------------|
| Igbal Rahimli | @IgbalRahimli | backend                     | file management, cache handling                  |
| Ayhan Safarov | @0x6502ad     | backend, ci/cd and testing  | docker setup, pytest suite, routing              |
| Zaur Valiyev  | @ZaurValiyev  | frontend                    | designed pages, integrated web page with backend |
