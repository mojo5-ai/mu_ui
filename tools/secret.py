import base64
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5 as Cipher_PKC
from Crypto import Random
from Crypto.Hash import SHA256
from Crypto.Signature import PKCS1_v1_5 as Signature_PKC

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Hash import MD5

class RSASecret(object):
    def create_rsa_key(self):
        """
        创建RSA密钥
        步骤说明：
        1、从 Crypto.PublicKey 包中导入 RSA，创建一个密码
        2、生成 1024/2048 位的 RSA 密钥
        3、调用 RSA 密钥实例的 exportKey 方法，传入密码、使用的 PKCS 标准以及加密方案这三个参数。
        4、将私钥写入磁盘的文件。
        5、使用方法链调用 publickey 和 exportKey 方法生成公钥，写入磁盘上的文件。
        """

        # 伪随机数生成器
        random_gen = Random.new().read
        # 生成秘钥对实例对象：1024是秘钥的长度
        rsa = RSA.generate(1024, random_gen)

        # Server的秘钥对的生成
        private_pem = rsa.exportKey()
        with open("server_private.pem", "wb") as f:
            f.write(private_pem)

        public_pem = rsa.publickey().exportKey()
        with open("server_public.pem", "wb") as f:
            f.write(public_pem)

        # Client的秘钥对的生成
        private_pem = rsa.exportKey()
        with open("client_private.pem", "wb") as f:
            f.write(private_pem)

        public_pem = rsa.publickey().exportKey()
        with open("client_public.pem", "wb") as f:
            f.write(public_pem)

    # Server使用Client的公钥对内容进行rsa 加密
    def encrypt(self, plaintext):
        """
        client 公钥进行加密
        plaintext:需要加密的明文文本，公钥加密，私钥解密
        """

        # 加载公钥
        rsa_key = RSA.import_key(open("client_public.pem").read())

        # 加密
        cipher_rsa = Cipher_PKC.new(rsa_key)
        en_data = cipher_rsa.encrypt(plaintext.encode("utf-8"))  # 加密

        # base64 进行编码
        base64_text = base64.b64encode(en_data)

        return base64_text.decode()  # 返回字符串

    # Client使用自己的私钥对内容进行rsa 解密
    def decrypt(self, en_data):
        """
        en_data:加密过后的数据，传进来是一个字符串
        """
        # base64 解码
        base64_data = base64.b64decode(en_data.encode("utf-8"))

        # 读取私钥
        private_key = RSA.import_key(open("client_private.pem").read())

        # 解密
        cipher_rsa = Cipher_PKC.new(private_key)
        data = cipher_rsa.decrypt(base64_data, None)

        return data.decode()

    # Server使用自己的私钥对内容进行签名
    def signature(self, data: str):
        """
         RSA私钥签名
        :param data: 明文数据
        :return: 签名后的字符串sign
        """

        # 读取私钥
        private_key = RSA.import_key(open("server_private.pem").read())
        # 根据SHA256算法处理签名内容data
        sha_data = SHA256.new(data.encode("utf-8"))  # b类型

        # 私钥进行签名
        signer = Signature_PKC.new(private_key)
        sign = signer.sign(sha_data)

        # 将签名后的内容，转换为base64编码
        sign_base64 = base64.b64encode(sign)
        return sign_base64.decode()

    # Client使用Server的公钥对内容进行验签

    def verify(self, data: str, signature: str) -> bool:
        """
        RSA公钥验签
        :param data: 明文数据,签名之前的数据
        :param signature: 接收到的sign签名
        :return: 验签结果,布尔值
        """
        # 接收到的sign签名 base64解码
        sign_data = base64.b64decode(signature.encode("utf-8"))

        # 加载公钥
        piblic_key = RSA.importKey(open("server_public.pem").read())

        # 根据SHA256算法处理签名之前内容data
        sha_data = SHA256.new(data.encode("utf-8"))  # b类型

        # 验证签名
        signer = Signature_PKC.new(piblic_key)
        is_verify = signer.verify(sha_data, sign_data)

        return is_verify


class RSASecret2(object):
    def encrypt_data(self, plaintext: str, public_key_pem: str) -> str:
        try:
            # 加载公钥
            public_key = serialization.load_pem_public_key(
                public_key_pem.encode('utf-8'),
                backend=default_backend()
            )

            # 将字符串转换为字节
            data_bytes = plaintext.encode('utf-8')

            # 使用公钥进行加密
            encrypted_data = public_key.encrypt(
                data_bytes,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )

            # 将加密后的数据进行 Base64 编码
            encrypted_data_base64 = base64.b64encode(encrypted_data).decode('utf-8')

            return encrypted_data_base64
        except Exception as e:
            print(f"公钥加密异常 msg:{e}")
            return None

    def decrypt_data(encrypted_data_base64: str, private_key_pem: str) -> str:
        try:
            # 加载私钥
            private_key = serialization.load_pem_private_key(
                private_key_pem.encode('utf-8'),
                password=None,
                backend=default_backend()
            )

            # 将 Base64 编码的字符串转换为字节
            encrypted_data = base64.b64decode(encrypted_data_base64)

            # 使用私钥进行解密
            decrypted_data = private_key.decrypt(
                encrypted_data,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None
                )
            )

            # 将解密后的字节转换为字符串
            decrypted_text = decrypted_data.decode('utf-8')

            return decrypted_text
        except Exception as e:
            print(f"私钥解密异常 msg:{e}")
            return None


class AESSecret:
    def __init__(self):
        # 密钥和偏移量
        self.key = b'XwKsGlMcdPMEhR1B'
        self.iv = b'1234567890123456'


    # 解密方法(Base64)
    def decrypt(self, word):
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        encrypted_data = base64.b64decode(word)
        decrypted_data = unpad(cipher.decrypt(encrypted_data), AES.block_size)
        return decrypted_data.decode('utf-8')

    # 加密方法(Base64)
    def encrypt(self, word):  # word为Json字符串
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        data = word.encode('utf-8')
        padded_data = pad(data, AES.block_size)
        encrypted_data = cipher.encrypt(padded_data)
        return base64.b64encode(encrypted_data).decode('utf-8')

    # MD5哈希
    def md5(self, string):
        hash_object = MD5.new()
        hash_object.update(string.encode('utf-8'))
        return hash_object.hexdigest()


if __name__ == '__main__':

    """公钥、私钥"""
    public_key_pem = """-----BEGIN PUBLIC KEY-----
        MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQC7u85Xpsy5gr22Bx9Ec3iqJLkXOuPwkUSFWwUaizYeVmEb5x5n2UF8lC+CYFn6+trLPR8/Y49tltIaiER1nrzLhyIK8yRlQNpIos2YnH/urMTQXi2M+oCPypSrbbNPEp+ZvPXJeQkLhf1mFHUUrcIUjbaVh+1+VwBw1p57z3fb0QIDAQAB
        -----END PUBLIC KEY-----"""
    private_key_pem = """-----BEGIN PRIVATE KEY-----
    MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQDIquqBu7UuA68Z
    d54trV/Ln8BO35+WMdIi0H0J6cPRoJYqE2AvMK4IS65h1khSrOOeAB8VckfpmO35
    /xjScAzCVDa8SIGTdoSeOxg8i7UL7Xrs/ulqx1ikoT0oA4fDnjnvCW9f7z955ymK
    BqzqA8fzJkOPqsXRU/vceX7WgdBYObNdb7mGegLGqFfp6vJV81Al3lID2E6X7nmE
    dtcPoZOPT7exZDO/KAk9O+k3Ajg9PKE0THJ0t5Ew++FsgzYpFZwfIIGf5D0tEjUM
    TqFVbiNb1bH1bo1A7f/l7g7iURHFw5lD/Z0e+wIlc7nFaDKTg10nfMeyjjqn5Cb3
    brGUnRpzAgMBAAECggEBAKxy/b9qEgUuU08+lihJA7dZXYoq8dnAjQcwRxS62XcQ
    W5xjNFi5rAYjDAS2g0bRn3cMQapLoPNmYrViffFzK/PhLXzXjsusocHdpTF7Gqba
    erarRutlz48Dpiv6BLWfB8ieQiGe2N0pRHCC1hzyDOav7oXLy97eHudVXiR4QRVf
    Ueg+GF8fWfJOmrCXv/y6npcWWqL88r18s+XWuXHUqXSUEmFBYV1+SoxoU/m7z4up
    6fHQBNsEDhjw308VfJ0zdhELkcMBwOsw3gxvVZRd0z1nB47rB8toPGBBoMATbtX/
    +EXjuoyMfKirBUa4C/YaBQJIth21OUPRcDVpEzWuEIkCgYEA95oNxh5KBXzB+TAi
    XJDFKX+qArG8YR3HH+x9+iOcSFbjAprh8oBFFJ47OnXKV6oPX5wtaRPfq93sVJIL
    rRBmfdlE/zpT/71hGziwP5jhbAvhTlR+83h9QEDPkFwpp+D6Kx/yGbza/UjrHUEG
    FkEWkQ4a1N1fuwFtSyiK/3F55x0CgYEAz3lUUiwocHFWbC8FNpCxLKoCUjJHnCPo
    Y+eWCBiPcKjY9vi82dtuR7iTVAreMPLXV2LQMa+/NG6iFArGrlMPWN6aEzWwcJOY
    wA8FOtoqXXQrxAEkAXFZ1hxMfk6lIB2i/3PWyO5JOx+Y+G9StAlq0vYWzE8M97BX
    van3UL6hAs8CgYBN9MkFaZ/wnlkMNeV7s3EAIdvLQV6ITTHWkUUQromUFRcgSNd+
    3Hfjh/Yp79AnTbnNZoS9oq43lIXGEr1uXc2HLhMVMK4lxOCAC5ciTuYaeJsVaHEY
    AwWcZ0tyrjHHU4Qwc7xr8hQYzw6HhWN/Ojr6rLAx+Qkc/dQFZ9xrlLTG2QKBgCne
    yH+U3cxjcxd+HcU3SipDXRiNgRonvPx8fjDAFCKeULr209X7jLP4sfLiBplGSOMf
    0/hTCXlhYmA9FH+Vz6EVu25pBWSSxN7tqRaJdMdLbJGv0T5hS8oECAPthzGGCaEY
    FZ6TSEAgTlTE0qH2zJIqi8tLoMhT1EE4jerDrebNAoGAUj5DuXdEBC1vxVl821GT
    l9RIPueFiHDV5EDE2Ra5KzdGRM3Q/f1rs1ZVxLSNofUQjpDAka2x7pI01YYQsHfx
    LKg0IrPbZiJ0LboIGO9LqwV4W25H8iwKrsGnApjVURqBBup01srYIN2aDF6f1FEx
    KCdBMN7cY0eARKs6uixNkt4=
    -----END PRIVATE KEY-----"""

    # ---------------------------------

    """RSASecret2 示例"""
    # 待加密数据
    data_to_encrypt = "longhongyi"
    # 加密
    encrypted_data = RSASecret2.encrypt_data(data_to_encrypt, public_key_pem)
    print("加密后的数据:", encrypted_data)
    # # 待解密数据
    # data_to_decrypted = "MI7sYvq4Nh6NoBSiWe9wAAhagb3rnG7UsAZOqsS0agYjg58HSn6r/tcAEf0SGXM4MhypylqbQTO9/4up//4cTKQcxPmmoLuqsj7ogBF6yWvpDYQCVie8aA2LePDnJRVS1x2dCQOT61pZQxKAzSXPS6Xza1JgXKYbQuavX/BwqFE="
    # # 解密
    # decrypted_data = decrypt_data(data_to_decrypted, private_key_pem)
    # print("解密后的数据:", decrypt_data(encrypted_data, private_key_pem))

    # ---------------------------------

    """RSASecret 示例"""
    mrsa = RSASecret()
    # mrsa.create_rsa_key()
    e = mrsa.encrypt('2222')
    d = mrsa.decrypt(e)
    print(e)
    print(d)
    # ---------------------------------
    sign_data = mrsa.signature("call me dada")
    is_verify = mrsa.verify(data="call me dada", signature=sign_data)
    print("签名：\n", sign_data)
    print("验签：\n", is_verify)

    # ---------------------------------

    """AESSecret 示例用法"""
    encrypted_text = AESSecret.encrypt('{"key": "value"}')
    print(f"Encrypted: {encrypted_text}")

    decrypted_text = AESSecret.decrypt(encrypted_text)
    print(f"Decrypted: {decrypted_text}")

    hashed_text = AESSecret.md5('example string')
    print(f"MD5: {hashed_text}")
