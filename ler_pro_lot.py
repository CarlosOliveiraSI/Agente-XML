import xml.etree.ElementTree as ET
from pathlib import Path


def achar_texto(elem, tag_fim):
    for e in elem.iter():
        if e.tag.endswith(tag_fim):
            return (e.text or "").strip()
    return ""


def ler_pro_lot(caminho_arquivo: str):
    path = Path(caminho_arquivo)

    if not path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path}")

    if path.is_dir():
        raise IsADirectoryError(f"Você passou uma PASTA. Precisa passar um ARQUIVO .xml: {path}")

    tree = ET.parse(path)
    root = tree.getroot()

    prot = None
    for e in root.iter():
        if e.tag.endswith("protNFe"):
            prot = e
            break

    if prot is None:
        return {
            "ok": False,
            "erro": "Não achei <protNFe> no XML (talvez não seja pro-lot ou é outro tipo de retorno)."
        }

    cstat = achar_texto(prot, "cStat")
    motivo = achar_texto(prot, "xMotivo")

    return {
        "ok": True,
        "cStat": cstat,
        "xMotivo": motivo,
    }


if __name__ == "__main__":
    
    arquivo = r"C:\Users\carlo\OneDrive\Área de Trabalho\LogNFCe\24651127-pro-lot.xml"

    resultado = ler_pro_lot(arquivo)

    if not resultado["ok"]:
        print("ERRO:", resultado["erro"])
    else:
        print("cStat:", resultado["cStat"])
        print("xMotivo:", resultado["xMotivo"])

        if resultado["cStat"] == "100":
            print("STATUS: AUTORIZADOgi")
        else:
            print("STATUS: REJEITADO/OUTRO")