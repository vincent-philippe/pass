#!/bin/sh
set -e

# initialize sqlite db if needed
if [ ! -f /usr/src/app/data/database.sqlite ]; then
    echo "Initialized new database file."
    touch /usr/src/app/data/database.sqlite
fi

exec tail -f /dev/null