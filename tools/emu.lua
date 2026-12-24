-- generic harness: env CK_SCRIPT = lua file returning {frames=N, inputs={{from,to,"Button"}...}, snaps={..}, snapevery=n, hook=function(frame) end}
local cpu = manager.machine.devices[":maincpu"]
mem = cpu.spaces["program"]
-- VRAM shadow via VDC port taps
vram = {}; for i=0,0xffff do vram[i]=0 end
local ar, mawr, lo, regs = 0, 0, 0, {}
vtap = mem:install_write_tap(0x1fe000, 0x1fe003, "vdc", function(off, data, mask)
  local p = off & 3
  if p == 0 then ar = data & 0x1f
  elseif p == 2 then
    if ar == 0 then mawr = (mawr & 0xff00) | data
    elseif ar == 2 then lo = data
    else regs[ar] = ((regs[ar] or 0) & 0xff00) | data end
  elseif p == 3 then
    if ar == 0 then mawr = (mawr & 0xff) | (data << 8)
    elseif ar == 2 then
      vram[mawr & 0xffff] = lo | (data << 8)
      local inc = ({1,32,64,128})[(((regs[5] or 0) >> 11) & 3) + 1]
      mawr = (mawr + inc) & 0xffff
    else regs[ar] = ((regs[ar] or 0) & 0xff) | (data << 8) end
  end
end)
vregs = regs
local H = {}
function H.dump_vram(path)
  local f = io.open(path, "wb")
  local t = {}
  for i=0,0xffff do t[#t+1] = string.char(vram[i] & 0xff, vram[i] >> 8) end
  f:write(table.concat(t)); f:close()
end
function H.dump_ram(path)  -- 8K work RAM at physical 0x1f0000
  local f = io.open(path, "wb"); local t = {}
  for i=0,0x1fff do t[#t+1] = string.char(mem:read_u8(0x1f0000+i)) end
  f:write(table.concat(t)); f:close()
end
H.mem=mem; H.vram=vram; H.regs=regs; H.cpu=cpu
local cfg = loadfile(os.getenv("CK_SCRIPT"))(H)
local frame = 0
local fields = {}
for pname, port in pairs(manager.machine.ioport.ports) do
  for fname, field in pairs(port.fields) do fields[fname] = field end
end
local snapset = {}
for _, f in ipairs(cfg.snaps or {}) do snapset[f] = true end
local btn = {"P1 Run","P1 Select","P1 Button I","P1 Button II","P1 Up","P1 Down","P1 Left","P1 Right"}
sub = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if cfg.load and frame == 2 then manager.machine:load(cfg.load) end
  local held = {}
  for _, i in ipairs(cfg.inputs or {}) do
    if frame >= i[1] and frame <= i[2] then held[i[3]] = true end
  end
  if cfg.inputfn then for _, n in ipairs(cfg.inputfn(frame) or {}) do held[n] = true end end
  for _, name in ipairs(btn) do fields[name]:set_value(held[name] and 1 or 0) end
  if cfg.hook then local ok,e=pcall(cfg.hook,frame); if not ok then print("HOOKERR",e); manager.machine:exit() end end
  if snapset[frame] or (cfg.snapevery and frame % cfg.snapevery == 0) then
    manager.machine.video:snapshot()
  end
  if cfg.save and frame == cfg.frames - 5 then manager.machine:save(cfg.save) end
  if frame >= cfg.frames then
    if cfg.atexit then local ok,e=pcall(cfg.atexit); if not ok then print("EXITERR",e) end end
    manager.machine:exit()
  end
end)
