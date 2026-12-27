import os, re
import UnityPy
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator

ASSET_RE = re.compile(r"level\d+|resources\.assets|sharedassets\d+\.assets|globalgamemanagers\.assets")


class _Node:
    def __init__(self, n, type_):
        self.m_Level, self.m_Type, self.m_Name, self.m_MetaFlag = n.m_Level, type_, n.m_Name, n.m_MetaFlag


def load(data):
    gen = TypeTreeGenerator("2020.3.2f1")
    gen.load_local_dll_folder(os.path.join(data, "Managed"))
    original = gen.get_nodes

    def get_nodes(*a, **k):
        # TypeTreeGeneratorAPI labels string[] as 'string'; relabel it as a vector.
        nodes = original(*a, **k)
        out = []
        for i, n in enumerate(nodes):
            t = n.m_Type
            if t == "string" and i + 3 < len(nodes) and nodes[i + 1].m_Type == "Array" and nodes[i + 3].m_Type != "char":
                t = "vector"
            out.append(_Node(n, t))
        return out

    gen.get_nodes = get_nodes
    env = UnityPy.load(data)
    env.typetree_generator = gen
    return env


def behaviours(env):
    for obj in env.objects:
        if obj.type.name != "MonoBehaviour" or not ASSET_RE.fullmatch(obj.assets_file.name):
            continue
        try:
            cls = obj.parse_monobehaviour_head().m_Script.read().m_ClassName
        except Exception:
            continue
        yield obj, cls


# (class, path with [] for list indexes) -> category. Only these are ever rewritten.
FIELDS = {
    ("CallerProfile", "callTranscription"): "calls",
    ("MonsterProfile", "monsterName"): "names",
    ("MonsterProfile", "monsterDescription"): "entries",
    ("MonsterProfile", "arcadeCalls[]"): "arcade",
    ("CallerController", "randomCallerIntros[]"): "arcade",
    ("CallerController", "randomCallerOutros[]"): "arcade",
    ("AnimatedText", "textFrames[]"): "ui",
    ("TextMeshProUGUI", "m_text"): "ui",
    ("TextMeshPro", "m_text"): "ui",
    ("TMP_Dropdown", "m_Options.m_Options[].m_Text"): "ui",
    ("CurrentCallerSpriteSwapper", "callerSprites[].message"): "ui",
    ("CheerMeterBehavior", "meterLabel"): "ui",
    ("ArtbookPage", "title"): "artbook",
    ("ArtbookPage", "description"): "artbook",
    ("Email", "sender"): "emails",
    ("Email", "subjectLine"): "emails",
    ("Email", "emailBody"): "emails",
    ("TextFileExecutable", "myContent"): "ui",
    ("CallerProfile", "callerName"): "callers",
}


def walk(node, path=""):
    """Yields (container, key, normalized_path, value) for every string."""
    items = node.items() if isinstance(node, dict) else enumerate(node)
    for k, v in items:
        p = (f"{path}.{k}" if path else k) if isinstance(node, dict) else f"{path}[]"
        if isinstance(v, str):
            yield node, k, p, v
        elif isinstance(v, (dict, list)):
            yield from walk(v, p)
