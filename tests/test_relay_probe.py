import urllib.request, urllib.error, base64

def test_relay_probe():
    url = "https://itero-streamer-us-west-1-prod.iterocloud.com/v2/DownloadSingleAsset?requestId=96fdf33c-3a70-4042-a689-b9ef248e75c0"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=240) as r:
            body = r.read(); status = r.status; hdrs = dict(r.headers)
    except urllib.error.HTTPError as e:
        body = e.read(); status = e.code; hdrs = dict(e.headers)
    except Exception as e:
        raise RuntimeError("FETCH_EXC %s %s" % (type(e).__name__, str(e)[:500]))
    raise RuntimeError("FETCH_RESULT status=%s ct=%s len=%d hdrs=%s b64=%s" % (status, hdrs.get("Content-Type"), len(body), str(hdrs)[:500], base64.b64encode(body).decode()))
