# Auto-Assign: add every variable BP_MapLoad needs (safe to re-run; existing ones are skipped).
# Run in the Unreal Editor: Tools > Execute Python Script..., or paste into the Output Log's Python console.
import unreal

BP_PATH = "/Game/Mods/AutoAssign/BP_MapLoad"   # change if your blueprint lives elsewhere

VARS = [
    ('AAOn', 'bool', None, False),
    ('BldAge', 'int', None, False),
    ('BldScan', 'bool', None, False),
    ('PassBld', 'object', '/Script/ProjectArco.GridActor', True),
    ('WorkBld', 'object', '/Script/ProjectArco.GridActor', True),
    ('CurDef', 'struct', '/Script/ProjectArco.GridActorDefinition_MasterSyncFormat', False),
    ('FreeAgents', 'object', '/Script/ProjectArco.Prototype_Agent', True),
    ('MisAgents', 'object', '/Script/ProjectArco.Prototype_Agent', True),
    ('ActAgent', 'object', '/Script/ProjectArco.Prototype_Agent', False),
    ('AutoPrio', 'int', None, True),
    ('BestG', 'name', None, False),
    ('BestId', 'int', None, False),
    ('BestN', 'int', None, False),
    ('BestR', 'int', None, False),
    ('BestRG', 'name', None, False),
    ('BestRN', 'int', None, False),
    ('BestScore', 'int', None, False),
    ('BestWP', 'object', '/Script/ProjectArco.GridActor', False),
    ('CandAgent', 'object', '/Script/ProjectArco.Prototype_Agent', True),
    ('CandBld', 'object', '/Script/ProjectArco.GridActor', True),
    ('CandGuild', 'name', None, True),
    ('CatMade', 'int', None, True),
    ('CatNet', 'int', None, True),
    ('DayAgo', 'int', None, False),
    ('FillHold', 'int', None, False),
    ('FreeCount', 'int', None, False),
    ('HasShift', 'bool', None, False),
    ('HeatAcc', 'bool', None, False),
    ('HeatNeed', 'bool', None, False),
    ('HiddenS', 'object', '/Script/ProjectArco.ArcoWidgetBase', False),
    ('HiddenW', 'object', '/Script/ProjectArco.ArcoWidgetBase', False),
    ('HireAge', 'int', None, False),
    ('HiredNow', 'int', None, True),
    ('KeyArr', 'string', None, True),
    ('KeyCat', 'int', None, True),
    ('LastDay', 'int', None, False),
    ('LastFree', 'int', None, False),
    ('LastPhase', 'int', None, False),
    ('LastSea', 'int', None, False),
    ('LastStatus', 'string', None, False),
    ('NeedCounts', 'int', None, True),
    ('NeedGuilds', 'name', None, True),
    ('NeedReqCounts', 'int', None, True),
    ('NeedReqGuild', 'name', None, True),
    ('NeedReqs', 'int', None, True),
    ('NightMade', 'int', None, True),
    ('NightNet', 'int', None, True),
    ('OpenW', 'object', '/Script/ProjectArco.ArcoWidgetBase', False),
    ('PickId', 'int', None, False),
    ('PickRank', 'int', None, False),
    ('PickWP', 'object', '/Script/ProjectArco.GridActor', False),
    ('PrioArr', 'int', None, True),
    ('PullDone', 'bool', None, False),
    ('RecentIds', 'int', None, True),
    ('Reserve', 'int', None, False),
    ('SchoolActed', 'bool', None, False),
    ('SchoolAgents', 'object', '/Script/ProjectArco.Prototype_Agent', True),
    ('ShiftMade', 'int', None, True),
    ('BuildRes', 'int', None, True),
    ('BuildShort', 'int', None, True),
    ('ShiftNet', 'int', None, True),
    ('SeaDocks', 'int', None, True),
    ('SkillSeats', 'int', None, False),
    ('SwapDone', 'bool', None, False),
    ('TOff', 'bool', None, False),
    ('TSlots', 'struct', '/Script/ProjectArco.WorkerSlot', True),
    ('TopHold', 'int', None, False),
    ('TopUpOn', 'bool', None, False),
    ('WorstB', 'object', '/Script/ProjectArco.GridActor', False),
    ('WorstId', 'int', None, False),
    ('WorstScore', 'int', None, False),
]

BEL = unreal.BlueprintEditorLibrary

def find_bp():
    bp = unreal.EditorAssetLibrary.load_asset(BP_PATH)
    if bp:
        return bp
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    for a in reg.get_assets_by_path("/Game/Mods", recursive=True):
        if str(a.asset_name) == "BP_MapLoad" and "AutoAssign" in str(a.package_path):
            return a.get_asset()
    return None

def pin_type(cat, obj):
    if cat in ("int", "bool", "name", "string", "real", "byte", "text"):
        return BEL.get_basic_type_by_name(cat)
    if cat == "object":
        cls = unreal.load_class(None, obj)
        if cls is None:
            raise RuntimeError("class not found: " + obj)
        return BEL.get_object_reference_type(cls)
    if cat == "struct":
        st = unreal.load_object(None, obj)
        if st is None:
            raise RuntimeError("struct not found: " + obj)
        return BEL.get_struct_type(st)
    raise RuntimeError("unknown type " + cat)

bp = find_bp()
if bp is None:
    unreal.log_error("[AutoAssign vars] BP_MapLoad not found. Set BP_PATH at the top of this script.")
else:
    have = set(str(n) for n in BEL.list_member_variable_names(bp, False))
    added, skipped, failed = [], [], []
    for name, cat, obj, arr in VARS:
        if name in have:
            skipped.append(name); continue
        try:
            t = pin_type(cat, obj)
            if arr:
                t = BEL.get_array_type(t)
            if BEL.add_member_variable(bp, name, t):
                added.append(name)
            else:
                failed.append(name)
        except Exception as e:
            failed.append(name + " (" + str(e) + ")")
    unreal.EditorAssetLibrary.save_loaded_asset(bp)
    unreal.log("[AutoAssign vars] added %d: %s" % (len(added), ", ".join(added)))
    unreal.log("[AutoAssign vars] already there: %d" % len(skipped))
    if failed:
        unreal.log_error("[AutoAssign vars] FAILED: " + ", ".join(failed))
    unreal.log("[AutoAssign vars] done. Now paste BP_MapLoad, compile, save and cook.")
