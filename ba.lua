local component = require("component")
local fs = require("filesystem")
local gpu = component.gpu
local computer = require("computer")

local f = fs.open("/home/test.esvf")

-- This code is awful
local buffer_size = 2048 -- default max
local buffer = f:read(buffer_size)
local buffer_i = 1
function Read(n)
  if buffer_i+n <= buffer_size then
    buffer_i = buffer_i+n
    return buffer:sub(buffer_i-n,buffer_i-1)
  end

  local data = buffer:sub(buffer_i,buffer_size)
  n = n-(buffer_size-buffer_i)
  buffer_i = n
  buffer = f:read(buffer_size)
  
  return data..buffer:sub(buffer_i-n,buffer_i-1)
end

local nf = 0
local start = computer.uptime()

gpu.setBackground(0x000000)
gpu.fill(1,1,128,48, " ")
while true do
  local t = computer.uptime()-start
  gpu.set(1,50, "Memory usage: "..tostring(100-math.ceil(computer.freeMemory()/computer.totalMemory()*100).."% used memory        "))
  if t < nf/30 then
    computer.pullSignal(0)
    goto continue
  end
  
  local data = Read(2)
  if data == nil then
    break
  end
  while data ~= "\0\0" do
    local b0 = data:sub(1,1):byte()
    local b1 = data:sub(2,2):byte()

    local color = ((b0 >> 6)*255//3)*0x010101
    local x = b0&63
    local y = b1&63
    local w = 1
    local h = 1

    if b1&128 ~= 0 then
      w = Read(1):byte()
    end
    if b1&64 ~= 0 then
      h = Read(1):byte()
    end

    gpu.setBackground(color)
    gpu.fill(x*2+1,y+1, w*2,h, " ")

    data = Read(2)
  end
  nf = nf + 1

  gpu.setBackground(0)
  gpu.set(1,49, "frame: "..tostring(nf).." ("..tostring(nf/30).."s)                    ")

  ::continue::
end
print("Done")