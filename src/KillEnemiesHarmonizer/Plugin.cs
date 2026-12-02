using BepInEx;
using BepInEx.Logging;
using HarmonyLib;
using UnityEngine;

namespace KillEnemiesHarmonizer
{
    internal class Runner : MonoBehaviour { }

    /// <summary>Makes mods that change what happens when an enemy dies work together. It has no rules, items or rewards of its
    /// own, and does nothing without those mods: with none of them installed it doesn't patch anything or write a settings file.</summary>
    [BepInPlugin(Guid, Name, Version)]
    [BepInDependency("ainavt.lc.lethalconfig", BepInDependency.DependencyFlags.SoftDependency)]
    // every supported mod, so they've all loaded (and added their patches) before this one starts
    [BepInDependency("Entity378.sellbodies", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("com.velddev.enhancedmonsters", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("com.malco.lethalcompany.moreshipupgrades", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("GoldenKitten.GetLootForKills", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("com.MamboDancer.MobDrops", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("SilasMeyer.EnemyLoot", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("Jack.MoneyForKills", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("doggosuki.Huntdown", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("deadbegone", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("nwnt.EverythingCanDieAlternative", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("nwnt.EverythingCanDie", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("com.chillosophia.deathanimations", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("GoldenKitten.FairAI", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("fandovec03.NaturalSelection", BepInDependency.DependencyFlags.SoftDependency)]
    [BepInDependency("JacobG5.LostEnemyFix", BepInDependency.DependencyFlags.SoftDependency)]
    public class Plugin : BaseUnityPlugin
    {
        public const string Guid = "nine78.killenemiesharmonizer", Name = "Kill Enemies Harmonizer", Version = "0.1.0";
        internal static ManualLogSource Log;

        void Awake()
        {
            Log = Logger;
            if (!Roster.Load()) return;
            var plan = Plan.Make();
            if (plan.Nothing)
            {
                // no settings file, no patches, no messages: as if it wasn't installed
                Log.LogInfo(plan.Installed.Count == 0 ? "None of the mods it supports are installed, so it does nothing."
                    : $"Installed: {string.Join(", ", plan.Installed)}. They don't need anything from it, so it does nothing.");
                return;
            }
            Plan.Current = plan;
            Settings.Bind(Config, plan);
            LethalConfigSupport.TryRegister(Config, "Makes mods that change what happens when an enemy dies work together. Does nothing on its own.", Logger,
                Settings.LiveKeys);
            Safety.Setup(new Harmony(Guid), plan);
            var go = new GameObject("KillEnemiesHarmonizer.Runner") { hideFlags = HideFlags.HideAndDontSave };
            DontDestroyOnLoad(go);
            go.AddComponent<Runner>().StartCoroutine(Support.ShowMessages());
            Log.LogInfo($"{Name} {Version} loaded. Installed: {string.Join(", ", plan.Installed)}. Working: {string.Join("; ", plan.Describe())}");
        }
    }
}
