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
import Link from "next/link"

export default function MainNav() {
    return (
        <NavigationMenu>
        <NavigationMenuList>
            <NavigationMenuItem>
            <NavigationMenuTrigger>Item One</NavigationMenuTrigger>
            <NavigationMenuContent>
                <Link href={'/'}>
                <NavigationMenuLink>Link</NavigationMenuLink>

                </Link>
            </NavigationMenuContent>
            </NavigationMenuItem>


        </NavigationMenuList>
        </NavigationMenu>
    )
  }