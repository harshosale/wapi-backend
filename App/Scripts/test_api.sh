#! /bin/bash

export WAPI_BACKEND_ENV=test &&
pytest -v . -W ignore::pytest.PytestCacheWarning &&
export WAPI_BACKEND_ENV=dev