import urllib.request

def test_relay_probe():
    url = "https://itero-streamer-us-west-1-prod.iterocloud.com/v2/DownloadSingleAsset?requestId=902fe8a9-19b5-4be3-93d2-33ee13dd1d02"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=120) as r:
            body = r.read()
            status = r.status
            ct = r.headers.get("content-type")
    except Exception as e:
        raise RuntimeError("FETCH_ERR " + type(e).__name__ + " " + str(e)[:1000])
    raise RuntimeError("FETCH_OK status=%s ct=%s len=%d head=%s" % (status, ct, len(body), body[:400]))
