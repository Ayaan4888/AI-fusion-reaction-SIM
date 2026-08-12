import { useNavigate } from "react-router-dom";

export default function Card({
  title,
  description,
  path,
  disabled = false,
}) {
  const navigate = useNavigate();

  const handleClick = () => {
    if (!disabled) {
      navigate(path);
    }
  };

  return (
    <div
      onClick={handleClick}
      className={`relative rounded-xl border border-slate-700 bg-slate-800 p-6 transition duration-300
      ${
        disabled
          ? "cursor-not-allowed opacity-70"
          : "cursor-pointer hover:border-cyan-400 hover:shadow-lg hover:shadow-cyan-500/20 hover:-translate-y-1"
      }`}
    >
      <h2 className="text-xl font-semibold text-white mb-2">
        {title}
      </h2>

      <p className="text-gray-400">
        {description}
      </p>

      {disabled && (
        <span className="absolute top-4 right-4 bg-yellow-500 text-black text-xs px-2 py-1 rounded-full">
          Coming Soon
        </span>
      )}
    </div>
  );
}