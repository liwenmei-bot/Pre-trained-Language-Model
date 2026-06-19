import re
import ssl

STORES = ("CA", "ROOT", "MY", "TRUST")

total_bad = 0
for storename in STORES:
    print(f"\n=== Windows store: {storename} ===")
    try:
        certs = ssl.enum_certificates(storename)
    except Exception as e:
        print(f"  无法枚举该存储区: {e}")
        continue
    print(f"  共 {len(certs)} 条证书")
    for i, (der, encoding, trust) in enumerate(certs):
        if encoding != "x509_asn":
            continue
        ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
        try:
            ctx.load_verify_locations(cadata=der)
        except ssl.SSLError as e:
            total_bad += 1
            hints = re.findall(rb"[ -~]{4,}", der)
            readable = [h.decode(errors="ignore") for h in hints[:6]]
            print(f"  [坏证书 #{i}] 长度 {len(der)} 字节 -> {e}")
            print(f"             可能的名称线索: {readable}")

print(f"\n共发现 {total_bad} 个有问题的证书")
if total_bad == 0:
    print("没有发现单独解析失败的证书,问题可能只在多个证书拼接在一起加载时才触发。")