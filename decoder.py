
import base64
import marshal
import zlib
import io
import sys
import dis

encoded_data = b'eJy0vU+rrml23ldV3ZIlxUkIBEMmoYbuifEHECKQjDMJeJaRqhEdHFlutcEEBZ6z33MGe888azgBS1iT5BPks9Q36JnBM49Sp7urnuv8rt9a91vGEag5u/b7Pn/ue/251rWude8//wL/98ff/f//8N3///U//u5/fv7FN1/87Zc//+rnP/nmy2++ev/FNz/5259+89O/+/J/+uLx5eOrv/vy8eWXX3zzB//LFz/7w2+/+PMv4ypffff/f/Td//+P31/pL774my/+16//zy9/9dsr/u5qf/Pl3371d198utanK/2br/7lT7+70k9++en7dbH/8tOFPv3/P/3uf7671D/+3aU+Xeibn3zz02/+4Js//OYffPNH3/zxN3/yf/3J33z533130X/2xZdf/MuvvvkvvrvoP/zNp+v85ief/ucPP/3Pp8v/5tN1f/PTT//zDz79z6fn/c2n1//NH3z3Pz/7k3/16Vf//t/++vr+H+++/8fL9/94fP+P99//48P3/3j9/h9v3//j4+//8ff/7n/+2Zff/uSvf/XLn3317Vf/5J9+++Uv/u8vfvlfffe7//hHf/rdf/3FX/7Fn337x3/6Fz//y5//67/65Z99etT/8Onx/4//9k//+S/++ld//i/+97/6s3/yw69/9pNvf/KLv/zVtz/93/7FL/7y2z/467/657/41c+++uU//O4L3375r3972d/9z3/96b/8yX2JT9f95X/z6X/+0Xf/86/+n//3v//tG3396Y2//vSUX3+dP//64/3zb//nPX5+4OcP+Pnltz+/u7/68dP/vN3/fP38C/UAv73Bd//1+2v/7p+/u9aH+47v8HDx8HYbPmfd9oN+9boffrn3e3uWt89//v0NP9av/J+fr/T7+fcf7/f+YJ/6/31JXub3fuAxeZVLH4Cv8Z+2uvpsxyVUO3/KLz7opXVx/V3/s/vJCy47fPY/y+r4V/3t3uGC8YVXrOR7uxfN+HdXfbu/+irr//tPvd4L8ya78vtrv/3uMT//FV+Rq8effX/ezcsf7nbdyxdv917X6Lpfidb6hpV9pyv5dt/xFbd5/eGftVJuAfpwzwWy2MCX+xXi3i/3E8UHfN/jAy/Y/diXdz98oF7v4gJ+0C+EWfM+12HBuBlhJBffjFv04HOEfTAkfcR3wwK3NwtTCDv8iMeLK9z7lRGYzsq3fn8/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'

def deobfuscate(data):
    # Decode
    try:
        decoded = base64.b64decode(data)
        decompressed = zlib.decompress(decoded)
        code_obj = marshal.loads(decompressed)
        return code_obj
    except Exception as e:
        return str(e)

code = deobfuscate(encoded_data)

if isinstance(code, str):
    print("Error:", code)
else:
    print(f"Deobfuscated code object: {code}")
    # Inspecting co_consts often reveals the payload string or next stage
    print("-" * 20)
    print("CO_CONSTS:")
    for i, c in enumerate(code.co_consts):
        print(f"{i}: {repr(c)[:200]}")
    
    print("-" * 20)
    print("CO_NAMES:")
    print(code.co_names)
    
    # Try to provide a full disassembly for analysis
    print("-" * 20)
    print("DISASSEMBLY:")
    dis.dis(code)

    # Some obfuscators store the next layer as a giant string in constants
    for c in code.co_consts:
        if isinstance(c, str) and ('import' in c or 'exec' in c or 'base64' in c):
             print("-" * 20)
             print("FOUND POTENTIAL SOURCE STRING:")
             print(c)
