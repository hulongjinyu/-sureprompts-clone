import Link from "next/link";
import { SITE } from "@/lib/site";

export default function Header() {
  return (
    <header className="border-b border-gray-200 bg-white/80 backdrop-blur sticky top-0 z-50">
      <div className="mx-auto max-w-6xl px-4 py-4 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2 font-bold text-xl">
          <span className="inline-block h-8 w-8 rounded-lg bg-brand-500 text-white grid place-items-center">
            S
          </span>
          <span>{SITE.name}</span>
        </Link>
        <nav className="hidden md:flex items-center gap-6 text-sm">
          <Link href="/prompts/" className="hover:text-brand-600">
            Prompts
          </Link>
          <Link href="/tools/" className="hover:text-brand-600">
            AI Tools
          </Link>
          <Link href="/blog/" className="hover:text-brand-600">
            Blog
          </Link>
          <Link href="/about/" className="hover:text-brand-600">
            About
          </Link>
        </nav>
      </div>
    </header>
  );
}
