// Studio record card takes — the Takes button on a phone's armed lane card: the selected clip's takes, in the list its clip note opens, without disarming first.
import { Show } from 'solid-js'
import common from '../StudioPage.module.css'
import { StudioTakesButton } from '../timeline/StudioTakesButton'
import { studioRecordCardTakes } from './record-card-takes'
import styles from './StudioRecord.module.css'

export function StudioRecordCardTakes() {
  return (
    <Show when={studioRecordCardTakes()}>
      {(loan) => (
        <Show when={loan().clip()}>
          {(clip) => (
            <StudioTakesButton
              clip={clip()}
              assets={loan().assets()}
              writable={loan().writable()}
              class={`${common.textButton} ${styles.cardTakes}`}
              onCommand={(command) => loan().onCommand(command)}
            />
          )}
        </Show>
      )}
    </Show>
  )
}
