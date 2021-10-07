#!/usr/bin/env bash

set -e
set -u

image=${ZBUILD_IMAGE:-gcr.io/dmz-vaticlabs-com/jenkins/conan-builder:7-latest}

zbuild="zbuild --image ${image}"

name="google-cloud-cpp"
version="1.30.1"

user="vatic"
channel="stable"

package="${name}/${version}@${user}/${channel}"

echo "Going to build and upload ${package}"

${zbuild} "conan user -c"
${zbuild} "conan user -r=conan-vatic -p vatic devtools"
${zbuild} "rm -rf ~/.conan/data/google_cloud_cpp"
${zbuild} "conan create . ${user}/${channel} --profile=gcc9 -s build_type=Release --build missing --build ${package}" && echo "GCC release done"
#${zbuild} "conan create . ${user}/${channel} --profile=gcc11 -s build_type=Release --build missing --build ${package}" && echo "GCC9 release done"
${zbuild} "conan create . ${user}/${channel} --profile=clang -s build_type=Debug --build missing --build ${package}" \
  && echo "clang release done"
{zbuild} "conan search ${package}"
#${zbuild} "conan upload -r=conan-vatic --all ${package}"
