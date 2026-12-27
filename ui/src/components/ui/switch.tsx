import * as React from "react"
import { Switch as P } from "radix-ui"
import { cn } from "cn"
export function Switch({className,...p}:React.ComponentProps<typeof P.Root>){return <P.Root data-slot="switch" className={cn("peer inline-flex h-8 w-14 shrink-0 items-center rounded-full p-1 outline-none focus-visible:ring-[3px] focus-visible:ring-ring/50 data-[state=checked]:bg-primary data-[state=unchecked]:bg-muted",className)} {...p}><P.Thumb data-slot="switch-thumb" className="block size-6 rounded-full bg-white shadow transition-transform data-[state=checked]:translate-x-6"/></P.Root>}
