"use server"
import { getServerSession } from "next-auth";
import { authOptions } from "@/lib/nextAuth";
import { NextResponse } from "next/server";

export async function GET(request: any) {
    const session = await getServerSession(authOptions)
    console.log(session)
    return NextResponse.json({msg: 'OK'})
}
