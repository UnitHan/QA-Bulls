import { getSettingsStore } from '../../../main/lib/store'
import { i18n, hasLocale } from '../../common/i18n'
import { app } from 'electron'
import { handleEvent } from './util'
import log from '../../common/log'
import { IpcGetLanguage } from '../../common/types'

const logger = log('language')

const store = getSettingsStore()

let language = 'ko'
export const get: IpcGetLanguage = function () {
  return language
}

export function init() {
  logger.info('init')

  const lang = store.get('language')
  const systemLanguage = resolveLocale(app.getLocale()) || 'ko'

  if (lang === 'system') {
    language = systemLanguage
  } else if (lang) {
    language = resolveLocale(lang) || 'ko'
  } else {
    language = 'ko'
  }

  i18n.locale(language)
  handleEvent('getLanguage', get)
}

function resolveLocale(locale: string) {
  if (hasLocale(locale)) {
    return locale
  }
  const [lang] = locale.split('-')
  if (hasLocale(lang)) {
    return lang
  }
}
