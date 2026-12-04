namespace Asgard.Systems
{
    /// <summary>The Yggdrasil blueprint, drawn one character per tile and run-length encoded (generated from content/structures.json by shadw-mod; do not edit).
    /// 75 wide, 92 tall, the ground at row 80.</summary>
    public static class YggdrasilBlueprint
    {
        public const int Width = 75;
        public const int Height = 92;
        public const int GroundRow = 80;

        public static readonly string[] Rows = new string[]
        {
            " 20G35 20",
            " 16G43 16",
            " 13G49 13",
            " 10G55 10",
            " 8G59 8",
            " 6G63 6",
            " 5G17.15R1.15G17 5",
            " 3G19.15R1.15G19 3",
            " 3G19.3T1.5T1.5R1.5T1.5T1.3G19 3",
            " 2G20.15R1.15G20 2",
            " 2G20.15R1.15G20 2",
            " 1G21.15R1.15G21 1",
            " 2G20.15R1.15G20 2",
            " 2G20.15R1.15G20 2",
            " 3G19.15R1.15G19 3",
            " 3G19.15R1.15G19 3",
            " 5G17.15R1.15G17 5",
            " 6G16.15R1.15G16 6",
            " 8G14.15R1.15G14 8",
            " 10G12.4C1c1.9R1.8C1c1.5G12 10",
            " 13G9.4c2.9R1.8c2.5G9 13",
            " 16G6L9.6R1.6L9G6 16",
            " 20G2B15R1B15G2 20",
            " 22B15R1B15 22",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 5B1 22B3.6R1.6B3 22B1 5",
            " 5B3 20B3.6R1.6B3 20B3 5",
            " 5B5 18B3.6R1.6B3 17p1B5 5",
            " 6B6 1B2 13B3.6R1.6B3 11p1 1B2 1B6 6",
            " 8B9 11B3.6R1p6B3 11B9 8",
            " 10B9 2B1 6B3.6R1.6B3 5p1B1 2B9 10",
            " 12B12 4B3.6R1.6B2p1 4B12 12",
            " 15B11 2B3.6R1.6B3 2B11 15",
            " 17B14.6R1.6B14 17",
            " 19B12.6R1.6B12 19",
            " 22B9.6R1.6B9 22",
            " 24B7p6R1.6B7 24",
            " 26B5.6R1.6B5 26",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1p6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3p6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1p6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3p6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1p6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28B3.6R1.6B3 28",
            " 28.9R1.6B3 28",
            " 28.9R1.6B3 28",
            " 28.9R1.6B3 28",
            " 28.9R1.6B3 28",
            "B36.3B36",
            "B36.3B36",
            " 25B11.3B11 25",
            " 22B14.3B14 22",
            " 17B14.13B14 17",
            " 12B19.2T1.10B19 12",
            " 7B24.13B24 7",
            " 2B29.13B29 2",
            " 25B6.1C1c1.7C1c1.1B6 25",
            " 25B6.1c2.7c2.1B6 25",
            " 25B25 25",
            " 25B25 25"
        };

        /// <summary>Row r as one character per tile.</summary>
        public static string Decode(int r)
        {
            string s = Rows[r];
            var sb = new System.Text.StringBuilder();
            int i = 0;
            while (i < s.Length)
            {
                char c = s[i++];
                int n = 0;
                while (i < s.Length && char.IsDigit(s[i]))
                {
                    n = n * 10 + (s[i++] - '0');
                }
                sb.Append(c, n);
            }
            return sb.ToString();
        }
    }
}
