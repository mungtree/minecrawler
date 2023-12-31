import NextAuth, { AuthOptions } from "next-auth"
import GoogleProvider from "next-auth/providers/google"
import GithubProvider from "next-auth/providers/github"
import { PrismaAdapter } from "@auth/prisma-adapter"
import { PrismaClient } from '@prisma/client';
import { authOptions } from "@/lib/nextAuth";

const prisma = new PrismaClient();
const handler = NextAuth(authOptions as AuthOptions)

export { handler as GET, handler as POST }