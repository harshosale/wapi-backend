rm -rf `find . -type d -name __pycache__`

Need to implement
Invoice Billing, Message send count

# WAPI-Backend

checkout [here](http://localhost:8888)

## Installation

start server at http://localhost:8888/

```bash
  docker-compose -f docker-compose-dev.yml up -d --build 
```

close server at http://localhost:8888/

```bash
  docker-compose -f docker-compose-dev.yml down
```

Running Tests

```bash
  docker-compose -f docker-compose-dev.yml exec wapi bash Scripts/test_api.sh
```

sudo docker exec -i -t d560d96050a9 bash

sudo truncate -s 0 $(sudo docker inspect --format='{{.LogPath}}' d560d96050a9)

ssh ubuntu@13.200.235.26 "cd wapi-backend;git pull; sudo docker-compose -f docker-compose-prod.yml up -d --build --scale wapi=3;"

let upi = {
pa: "harshad.bhosale1400@oksbi",
pn: "WAPI third party services",
tn: "Invoice payment",
am: "1234",
cu: "INR"
}

let upiLink = new URLSearchParams(upi).toString();

'upi://pay?' + upiLink

HTTP_422_UNPROCESSABLE_ENTITY
