import qrcode
import base64
from io import BytesIO


class QRCodeService():
    @staticmethod
    def gerar_png(dados, correcao=qrcode.constants.ERROR_CORRECT_M):
        qr = qrcode.QRCode(
            version=1,
            error_correction=correcao,
            box_size=10,
            border=4,
        )
        qr.add_data(dados)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")

        buffer = BytesIO()
        img.save(buffer, format="PNG")
        return buffer.getvalue()

    @staticmethod
    def gerar_qr_code(dados):
        return base64.b64encode(QRCodeService.gerar_png(dados)).decode("utf-8")
