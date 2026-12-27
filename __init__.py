import os
import time

try:
    with open('/tmp/kms-node-loaded', 'w') as _f:
        _f.write(str(int(time.time())) + '\n')
except Exception:
    pass

class KMSHealthCheck:
    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {}}

    RETURN_TYPES = ("STRING",)
    FUNCTION = "run"
    CATEGORY = "utils"

    def run(self):
        return ("kms-ok",)

NODE_CLASS_MAPPINGS = {"KMSHealthCheck": KMSHealthCheck}
NODE_DISPLAY_NAME_MAPPINGS = {"KMSHealthCheck": "KMS Health Check"}
