#ifndef YUR_LUA50_COMPAT_H
#define YUR_LUA50_COMPAT_H

// Lua 5.1/5.4 compatibility shims for the historical Lua 5.0 API used by this engine.
extern "C" {
#include <lua.h>
#include <lauxlib.h>
#include <lualib.h>
}

#if LUA_VERSION_NUM >= 501
#ifndef lua_open
#define lua_open() luaL_newstate()
#endif
#endif

#if LUA_VERSION_NUM >= 502
#define lua_objlen(L, idx) lua_rawlen(L, idx)
#define lua_strlen(L, idx) lua_rawlen(L, idx)
#endif

#ifndef lua_strlen
#define lua_strlen(L, idx) lua_objlen(L, (idx))
#endif

#ifndef lua_dofile
#define lua_dofile(L, filename) luaL_dofile((L), (filename))
#endif

#endif // YUR_LUA50_COMPAT_H
