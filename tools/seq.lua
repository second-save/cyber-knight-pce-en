local H=...
-- CK_SEQ="I,D,U,L,R,II,RUN,SEL,-(wait)" one step per CK_GAP frames (default 70); snapshot before each press. CK_LOAD / CK_SAVE = state names
local names={I="P1 Button I",II="P1 Button II",U="P1 Up",D="P1 Down",L="P1 Left",R="P1 Right",RUN="P1 Run",SEL="P1 Select"}
local gap=tonumber(os.getenv("CK_GAP") or "70")
local inp,snaps,f={}, {}, 30
for tok in string.gmatch(os.getenv("CK_SEQ") or "", "[^,]+") do
  snaps[#snaps+1]=f-2
  local n,d=string.match(tok,"^(%a+):(%d+)$")   -- "L:120" = hold Left for 120 frames
  if n then inp[#inp+1]={f,f+tonumber(d),names[n]}; f=f+tonumber(d) end
  if names[tok] then inp[#inp+1]={f,f+4,names[tok]} end
  f=f+gap
end
snaps[#snaps+1]=f-2
return {snapevery=tonumber(os.getenv("CK_EVERY") or "0")>0 and tonumber(os.getenv("CK_EVERY")) or nil, atexit=function() if os.getenv("CK_DUMP") then H.dump_vram(os.getenv("CK_DUMP")) end end, frames=f+8, inputs=inp, snaps=snaps, load=(os.getenv("CK_LOAD") or "")~="" and os.getenv("CK_LOAD") or nil, save=(os.getenv("CK_SAVE") or "")~="" and os.getenv("CK_SAVE") or nil}
