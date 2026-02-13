import { FC, PropsWithChildren, useRef } from 'react'
import Style from './Copyable.module.scss'
import { notify } from 'share/renderer/lib/util'
import { t } from 'common/util'
import className from 'licia/className'

interface IProps {
  className?: string
}

export const Copyable: FC<PropsWithChildren<IProps>> = function (props) {
  const valueRef = useRef<HTMLDivElement>(null)

  function copyValue() {
    setTimeout(async () => {
      try {
        await navigator.clipboard.writeText(valueRef.current!.innerText)
        notify(t('copied'), { icon: 'info' })
      } catch (err) {
        console.error('Failed to copy:', err)
      }
    }, 200)
  }

  return (
    <div
      className={className(props.className, Style.container)}
      ref={valueRef}
      onClick={copyValue}
    >
      {props.children}
    </div>
  )
}
