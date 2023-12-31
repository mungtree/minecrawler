import { User } from "next-auth"
import Avatar from '@/components/specific/Avatar'

import { Button } from "@/components/ui/button"
import Link from "next/link"
import { ChevronRightIcon } from "@radix-ui/react-icons"

interface PageNavInterface {
    user?: User
    signed_in: boolean
    profile_link?: boolean
}
export default function PageNav(props: PageNavInterface) {
    let avatarimg = undefined
    let fallback = '?'
    if (props.user) {
        if (props.user.image) {
            avatarimg = props.user.image
        }
        else if (props.user.name && props.user.name.length >= 1) {
            let result = ''
            props.user.name.split(' ').slice(0, 2).forEach((piece) => result += piece[0]);
            fallback = result
        }
    }
    const avatar = (<Avatar img={avatarimg} fallback={fallback} link={props.profile_link}/>);
    const button = (
        <Button>
            <Link href={'/api/auth/signin'}>
                <div>Log In</div>
            </Link>
        </Button>
    )

    return (
        <nav className="flex flex-row w-full justify-between">
                <Link href='/'>
                    <h1>Minecrawler</h1>
                </Link>
                <div>
                    {props.signed_in ? avatar : button}
                </div>
        </nav>
    )
}
