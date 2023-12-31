"use server"
import PageNav from '@/components/page-nav'
import { User, getServerSession } from 'next-auth'
import { authOptions } from '@/lib/nextAuth'

export default async function Home() {
  const session = await getServerSession(authOptions)
  const user = session ? session.user as User : undefined

  return (
    <main className="flex min-h-screen flex-col p-12">
        <PageNav user={user} signed_in={session != null} profile_link/>
        <div>Hello</div>
    </main>
  )
}
