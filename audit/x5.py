from xp import *
H='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<model type="com.apple.IDECoreDataModeler.DataModel" documentVersion="1.0" lastSavedToolsVersion="22522" minimumToolsVersion="Automatic" sourceLanguage="Swift">\n'
P={
 "x_mismatch": H+'<entity name="E"></entit>\n</model>\n',
 "x_trunc_tag": H+'<entity name="E"',
 "x_trunc_doc": H+'<entity name="E"/>\n',
 "x_junk": "this is not xml",
 "x_amp": H+'<entity name="E&x"/>\n</model>\n',
 "x_attr_noquote": H+'<entity name=E/>\n</model>\n',
 "x_dup_attr": H+'<entity name="E" name="F"/>\n</model>\n',
 "x_two_roots": H+'</model><model/>',
 "x_lt": H+'<entity name="a<b"/>\n</model>\n',
 "x_badcomment": H+'<!-- x -- y -->\n</model>\n',
 "x_nonutf": "﻿"+H+'</model>\n',
 "x_ws": "   \n",
 "x_decl_only": '<?xml version="1.0"?>',
 "x_badenc": '<?xml version="1.0" encoding="KOI9"?>\n<model/>',
 "x_closeonly": "</model>",
 "x_entity_noname": H+'<entity representedClassName="E"/>\n</model>\n',
 "x_entity_emptyname": H+'<entity name=""/>\n</model>\n',
 "x_attr_noname": H+'<entity name="E"><attribute attributeType="String"/></entity>\n</model>\n',
}
run_probes("xe5", P, verbose=False)
