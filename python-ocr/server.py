import grpc
import tempfile

from concurrent import futures

import ktp_pb2
import ktp_pb2_grpc

from ocr import extract_text
from parser import parse_ktp

class KTPService(
    ktp_pb2_grpc.KTPServiceServicer
):

    def ScanKTP(self, request, context):

        print("Request masuk")

        with tempfile.NamedTemporaryFile(
            suffix=".jpg",
            delete=False
        ) as f:
            f.write(request.image)
            image_path = f.name

        print("File disimpan:", image_path)

        text = extract_text(image_path)

        print("OCR RESULT:")
        print(text)

        data = parse_ktp(text)

        return ktp_pb2.KTPResponse(
            nik=data["nik"],
            nama=data["nama"],
            tempat_lahir=data["tempat_lahir"],
            tanggal_lahir=data["tanggal_lahir"],
            jenis_kelamin=data["jenis_kelamin"],
            alamat=data["alamat"],
            agama=data["agama"],
            pekerjaan=data["pekerjaan"],
            kewarganegaraan=data["kewarganegaraan"],
            raw_text=text
        )

def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=10)
    )

    ktp_pb2_grpc.add_KTPServiceServicer_to_server(
        KTPService(),
        server
    )

    server.add_insecure_port("localhost:50051")
    server.start()

    print("OCR Server Running")

    server.wait_for_termination()

if __name__ == "__main__":
    serve()