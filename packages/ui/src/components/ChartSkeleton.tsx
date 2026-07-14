"use client";

import React from "react";
import { motion } from "framer-motion";
import { BarChart3, LineChart, PieChart } from "lucide-react";
import { Card } from "./Card";

interface ChartSkeletonProps {
  title: string;
  type?: "bar" | "line" | "pie";
  metrics?: { label: string; value: string | number; change?: string; trend?: "up" | "down" }[];
}

export const ChartSkeleton: React.FC<ChartSkeletonProps> = ({
  title,
  type = "bar",
  metrics = [],
}) => {
  return (
    <Card hoverable glow={false} className="flex flex-col h-full min-h-[300px]">
      {/* Title */}
      <div className="flex items-center justify-between mb-4 border-b border-white/5 pb-2">
        <h3 className="text-sm font-semibold text-white/90">{title}</h3>
        {type === "bar" && <BarChart3 className="w-4 h-4 text-primary-light" />}
        {type === "line" && <LineChart className="w-4 h-4 text-accent-light" />}
        {type === "pie" && <PieChart className="w-4 h-4 text-amber-400" />}
      </div>

      {/* Metrics Row */}
      {metrics.length > 0 && (
        <div className="grid grid-cols-2 lg:grid-cols-3 gap-4 mb-6">
          {metrics.map((m, idx) => (
            <div key={idx} className="flex flex-col p-2.5 bg-white/5 border border-white/5 rounded-xl">
              <span className="text-[10px] text-neutral/60 font-semibold uppercase">{m.label}</span>
              <span className="text-lg font-bold text-white mt-1">{m.value}</span>
              {m.change && (
                <span className={`text-[10px] font-bold mt-0.5 ${m.trend === "up" ? "text-accent" : "text-red-400"}`}>
                  {m.change}
                </span>
              )}
            </div>
          ))}
        </div>
      )}

      {/* Chart Canvas Mock */}
      <div className="flex-1 flex items-end justify-between gap-2.5 pt-4 px-2 min-h-[140px] relative border-l border-b border-white/10">
        {type === "bar" &&
          Array.from({ length: 12 }).map((_, idx) => {
            const heights = ["40%", "65%", "85%", "50%", "75%", "90%", "60%", "45%", "80%", "95%", "70%", "55%"];
            return (
              <motion.div
                key={idx}
                initial={{ height: 0 }}
                animate={{ height: heights[idx] }}
                transition={{ duration: 1, delay: idx * 0.05 }}
                className="w-full bg-gradient-to-t from-primary/50 to-primary-light rounded-t-sm max-w-[20px]"
              />
            );
          })}

        {type === "line" && (
          <div className="absolute inset-0 flex items-center justify-center">
            <svg className="w-full h-full overflow-visible" viewBox="0 0 400 120">
              <motion.path
                initial={{ pathLength: 0 }}
                animate={{ pathLength: 1 }}
                transition={{ duration: 1.5, ease: "easeInOut" }}
                d="M 10,110 Q 80,40 150,90 T 290,20 T 390,50"
                fill="none"
                stroke="url(#accent-grad)"
                strokeWidth="3.5"
              />
              <defs>
                <linearGradient id="accent-grad" x1="0" y1="0" x2="1" y2="0">
                  <stop offset="0%" stopColor="#10b981" />
                  <stop offset="100%" stopColor="#60a5fa" />
                </linearGradient>
              </defs>
            </svg>
          </div>
        )}

        {type === "pie" && (
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="relative w-28 h-28 rounded-full border-4 border-white/5 flex items-center justify-center bg-gradient-to-tr from-surface-dark to-neutral-dark">
              <svg className="absolute inset-0 w-full h-full -rotate-90">
                {/* 70% segment */}
                <circle cx="56" cy="56" r="48" fill="none" stroke="#3b82f6" strokeWidth="8" strokeDasharray="301" strokeDashoffset="90" />
                {/* 30% segment */}
                <circle cx="56" cy="56" r="48" fill="none" stroke="#10b981" strokeWidth="8" strokeDasharray="301" strokeDashoffset="301" className="translate-x-[2px] translate-y-[2px]" />
              </svg>
              <div className="text-center">
                <span className="text-[10px] text-neutral/50 font-bold block uppercase">Budget Status</span>
                <span className="text-base font-bold text-white">70% Spent</span>
              </div>
            </div>
          </div>
        )}
      </div>
    </Card>
  );
};
