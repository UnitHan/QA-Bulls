import { $, quote } from 'zx'
import path from 'path'
import normalizePath from 'licia/normalizePath.js'
import { fileURLToPath } from 'url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))

$.quote = quote

const version = '3.3.4'
const url = `https://github.com/Genymobile/scrcpy/releases/download/v${version}/scrcpy-server-v${version}`

const scrcpyDir = normalizePath(path.resolve(__dirname, '../resources'))
await $`curl -Lk ${url} > ${scrcpyDir}/scrcpy.jar`
