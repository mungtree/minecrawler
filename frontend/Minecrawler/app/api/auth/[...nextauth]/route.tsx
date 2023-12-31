import NextAuth from "next-auth"
import GoogleProvider from "next-auth/providers/google"
import GithubProvider from "next-auth/providers/github"
import { PrismaAdapter } from "@auth/prisma-adapter"
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();



const handler = NextAuth({
    adapter: PrismaAdapter(prisma),
    providers: [
        GithubProvider(
            {
                clientId: process.env.GITHUB_AUTH_ID as string,
                clientSecret: process.env.GITHUB_AUTH_SECRET as string
            }
        ),
        GoogleProvider(
            {
                clientId: process.env.GOOGLE_AUTH_ID as string,
                clientSecret: process.env.GOOGLE_AUTH_SECRET as string
            }
        )
    ]
})

export { handler as GET, handler as POST }