import type { Metadata, Viewport } from "next";
import "./globals.css";
export const metadata: Metadata = {
 title: "KRUSHYY Performance Lab — Play Without Limits",
 description: "Free PlayStation and Xbox controller testing, analog stick diagnostics, connection checks and console optimization guides."
};
export const viewport: Viewport = { themeColor: "#07090e", width: "device-width", initialScale: 1 };
export default function RootLayout({children}:{children:React.ReactNode}) { return <html lang="en"><body>{children}</body></html>; }
