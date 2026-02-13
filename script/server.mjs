import { $, fs, cd, quote } from 'zx'
import isWindows from 'licia/isWindows.js'
import path from 'path'
import { fileURLToPath } from 'url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const projectRoot = path.resolve(__dirname, '..')
const gradleUserHome = path.join(projectRoot, '.gradle-local')

$.quote = quote
$.verbose = true

// 로컬 Gradle 캐시 사용 (Windows Defender 문제 회피)
process.env.GRADLE_USER_HOME = gradleUserHome

cd('server')
const gradlew = isWindows ? 'gradlew.bat' : './gradlew'
await $`${gradlew} --no-daemon :server:assembleRelease`
await fs.remove('../resources/qabulls.dex')
await fs.move('qabulls.dex', '../resources/qabulls.dex')
