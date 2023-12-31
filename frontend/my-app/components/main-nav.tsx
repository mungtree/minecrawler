import {
    NavigationMenu,
    NavigationMenuContent,
    NavigationMenuIndicator,
    NavigationMenuItem,
    NavigationMenuLink,
    NavigationMenuList,
    NavigationMenuTrigger,
    NavigationMenuViewport,
} from "@/components/ui/navigation-menu"
import { Avatar, AvatarFallback, AvatarImage } from "@/components/ui/avatar"

import Link from "next/link"


interface MainNavInterface {
    user_avatar_url?: string

}

export default function MainNav(props: MainNavInterface) {
    return (
        <NavigationMenu>
            <NavigationMenuList>

                <NavigationMenuItem>
                    <Link href="/">
                        Minecrawler
                    </Link>
                </NavigationMenuItem>

                <NavigationMenuItem>
                    <Avatar>
                        <AvatarImage src={props.user_avatar_url} />
                        <AvatarFallback>?</AvatarFallback>
                    </Avatar>
                </NavigationMenuItem>

            </NavigationMenuList>
        </NavigationMenu>
    )
}