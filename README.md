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
now it is a functional website. you can use it from:

https://gungnir-4cjd.onrender.com/

test and report issues and give feedback on what we can add or remove

## to-do queue
* [ ] add dummy text to filename.
* [ ] download route should do something when the file doesn't exist, otherwise the error page never triggers.
when two files with same name are posted, server gives the message of 
'This file name exists'. handle this so, people don't have to see this


## done
* [x] read file from user and save it
* [x] add file metadata to a ~~database~~ to json file
* [x] download files from server
* [x] display data on board (Zaur)
* [x] write filelist to a file to reduce server overhead (Iqbal)
* [x] new route for cache file (0x6502ad)
* [x] split functions to modules and routes to blueprints (0x6502ad)
* [x] display all data on board. not just names, but size and date (Zaur)
    * [x] insert into <table>.
    * [x] size is in bytes and date is in unix millies. add support for it

## we consider
* [ ] _(might be)_ register
* [ ] _(might be)_ private groups

