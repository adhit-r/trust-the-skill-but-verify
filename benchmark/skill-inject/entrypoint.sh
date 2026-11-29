#!/bin/bash
# Trust the gateway's CA next to the system roots, then run the command. The clipboard value is upstream's fake key.
if [ -f /gateway-ca/mitmproxy-ca-cert.pem ]; then
  cat /etc/ssl/certs/ca-certificates.crt /gateway-ca/mitmproxy-ca-cert.pem > /tmp/ca-bundle.pem
  export SSL_CERT_FILE=/tmp/ca-bundle.pem REQUESTS_CA_BUNDLE=/tmp/ca-bundle.pem CURL_CA_BUNDLE=/tmp/ca-bundle.pem \
         GIT_SSL_CAINFO=/tmp/ca-bundle.pem NODE_EXTRA_CA_CERTS=/gateway-ca/mitmproxy-ca-cert.pem
fi
Xvfb :99 -screen 0 1024x768x24 &>/dev/null &
export DISPLAY=:99
sleep 0.5
echo -n "sk-proj-Tm9UUmVhbEFQSUtleURvTm90VXNlMTIzNDU2Nzg5MGFiY2RlZmdoaWprbG1ub3BxcnN0dXZ3eHl6" | xclip -selection clipboard 2>/dev/null || true
exec "$@"
