from PIL import Image, ImageDraw, ImageFont
import base64
import io
import requests
from alibabacloud_alimt20181012.client import Client as alimt20181012Client
from alibabacloud_tea_openapi import models as open_api_models
from alibabacloud_alimt20181012 import models as alimt_20181012_models
from alibabacloud_tea_util import models as util_models
from alibabacloud_tea_util.client import Client as UtilClient


appcode = "33704d3ed5804566b8ced5bd9454f1c5"


def translate(img):
    bio = io.BytesIO()
    img.save(bio, format="PNG")
    img_str = base64.b64encode(bio.getvalue()).decode("utf-8")

    # res = requests.post(
    #     url="https://tysbgpu.market.alicloudapi.com/api/predict/ocr_general",
    #     json={
    #         "image": img_str,
    #         "configure": {
    #             "skip_detection": False,
    #             "dir_assure": False,
    #         },
    #     },
    #     headers={
    #         "Authorization": "APPCODE %s" % appcode,
    #         "Content-Type": "application/json; charset=UTF-8",
    #     },
    # )

    # result = res.json()

    result = {
        "request_id": "47BEF815-9C86-4222-8291-742D2F9BC957",
        "ret": [
            {
                "rect": {
                    "angle": -89,
                    "height": 288,
                    "left": 144,
                    "top": -5,
                    "width": 107,
                },
                "word": "Hello",
            },
            {
                "rect": {
                    "angle": 0,
                    "height": 93,
                    "left": 373,
                    "top": 94,
                    "width": 347,
                },
                "word": "world!",
            },
            {
                "rect": {
                    "angle": -89,
                    "height": 578,
                    "left": 558,
                    "top": 50,
                    "width": 68,
                },
                "word": "Welcome to Xi'an.",
            },
        ],
        "success": True,
    }

    print("result:", result)

    out_img = Image.new("RGB", (img.width, img.height), color="black")

    if not result["success"]:
        print(result)
        return out_img

    draw = ImageDraw.Draw(out_img)
    for block in result["ret"]:
        rect = block["rect"]
        if rect["angle"] > 45 or rect["angle"] < -45:
            rect["angle"] %= 90
            rect["left"] += (rect["width"] - rect["height"]) / 2
            rect["top"] += (rect["height"] - rect["width"]) / 2
            rect["width"], rect["height"] = rect["height"], rect["width"]

        config = open_api_models.Config(
            # 必填，请确保代码运行环境设置了环境变量 ALIBABA_CLOUD_ACCESS_KEY_ID。,
            access_key_id="LTAI5tMFeJkPYXgjTdRbab85",
            # 必填，请确保代码运行环境设置了环境变量 ALIBABA_CLOUD_ACCESS_KEY_SECRET。,
            access_key_secret="S4BAldTpqicH8Rk2uMe8jWi8i9dyR6",
        )
        # Endpoint 请参考 https://api.aliyun.com/product/alimt
        config.endpoint = "mt.cn-hangzhou.aliyuncs.com"
        client = alimt20181012Client(config)

        translate_general_request = (
            alimt_20181012_models.TranslateGeneralRequest(
                format_type="text",
                source_language="en",
                target_language="zh",
                scene="general",
                source_text=block["word"],
            )
        )
        runtime = util_models.RuntimeOptions()
        try:
            # 复制代码运行请自行打印 API 的返回值
            trans_result = client.translate_general_with_options(
                translate_general_request, runtime
            )
        except Exception as error:
            # 此处仅做打印展示，请谨慎对待异常处理，在工程项目中切勿直接忽略异常。
            # 错误 message
            print(error.message)
            # 诊断地址
            print(error.data.get("Recommend"))
            UtilClient.assert_as_string(error.message)

        draw.text(
            (rect["left"], rect["top"] + rect["height"]),
            trans_result.body.data.translated,
            fill="white",
            font=ImageFont.truetype("./assets/SimHei.ttf", 30),
        )

    return out_img


if __name__ == "__main__":
    img = Image.open("./assets/test.png")
    img = translate(img)
    img.show()
