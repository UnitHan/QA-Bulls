import { $, fs, quote } from 'zx'
import isWindows from 'licia/isWindows.js'
import isMac from 'licia/isMac.js'
import normalizePath from 'licia/normalizePath.js'
import path from 'path'
import { fileURLToPath } from 'url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))

$.quote = quote

function resolvePath(...args) {
  return normalizePath(path.resolve(...args))
}

const adbDir = resolvePath(__dirname, '../resources/adb')

await fs.ensureDir(adbDir)

const platformToolsPath = resolvePath(
  adbDir,
  `platform-tools-latest-${isWindows ? 'windows' : 'darwin'}.zip`
)
const platformToolsDir = resolvePath(adbDir, 'platform-tools')
const downloadUrl = `https://dl.google.com/android/repository/platform-tools-latest-${
  isWindows ? 'windows' : isMac ? 'darwin' : 'linux'
}.zip`
await $`curl -Lk ${downloadUrl} > ${platformToolsPath}`

if (isWindows) {
  await $`powershell -Command "Expand-Archive -Force -Path '${platformToolsPath}' -DestinationPath '${adbDir}'"`
} else {
  await $`unzip -o ${platformToolsPath} -d ${adbDir}`
}

await fs.remove(platformToolsPath)

let files = ['adb']
if (isWindows) {
  files = ['adb.exe', 'AdbWinApi.dll', 'AdbWinUsbApi.dll']
}
for (let i = 0, len = files.length; i < len; i++) {
  const file = files[i]
  await fs.copy(resolvePath(platformToolsDir, file), resolvePath(adbDir, file))
}

await fs.remove(platformToolsDir)
