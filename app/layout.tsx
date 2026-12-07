import type { Metadata, Viewport } from "next";
import "./globals.css";
export const metadata: Metadata = {
 title: "KRUSHYY DELAY — PS5 Controller Tester",
 description: "Free browser-based PS5 DualSense controller tester, stick diagnostics, and 60Hz/120Hz setup guides for Chromebooks and computers."
};
export const viewport: Viewport = { themeColor: "#070b13", width: "device-width", initialScale: 1 };
export default function RootLayout({children}:{children:React.ReactNode}) { return <html lang="en"><body>{children}</body></html>; }
