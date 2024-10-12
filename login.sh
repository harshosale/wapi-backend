#! /bin/bash

npm_config_yes=true npx mudslide@latest -c "/creds/$1" login > ../tmp/login.txt